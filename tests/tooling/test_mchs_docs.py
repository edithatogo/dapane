"""Synthetic artifact and public-readback checks for MCHS Pages continuity."""

from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("mchs_docs", ROOT / "scripts/verify_mchs_docs.py")
assert SPEC and SPEC.loader
docs = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(docs)
COMMIT = "a" * 40


class DocsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.dist = self.root / "dist"
        self.source = self.root / "source"
        for name in (*docs.REQUIRED, "_astro/style.css", "_astro/app.js"):
            target = self.dist / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if name.endswith(".html"):
                target.write_text(
                    f'<link rel="canonical" href="{docs.page_url(name)}">'
                    f'<a href="{docs.BASE}">Home</a>'
                    f'<link rel="stylesheet" href="{docs.BASE}_astro/style.css">'
                    f'<script src="{docs.BASE}_astro/app.js"></script>'
                )
            else:
                target.write_text("synthetic artifact\n")
        schema = self.source / "public" / docs.SCHEMA
        schema.parent.mkdir(parents=True)
        schema.write_bytes((self.dist / docs.SCHEMA).read_bytes())

    def test_namespace_staging_and_public_bytes(self) -> None:
        output = self.root / "pages"
        receipt = docs.stage(self.dist, self.source, output, COMMIT)
        self.assertEqual([path.name for path in output.iterdir()], ["mchs"])
        self.assertFalse(receipt["public_deployment_verified"])
        self.assertEqual(receipt["html_pages"], 6)
        expected_receipt = docs.digest((output / "mchs" / docs.RECEIPT_NAME).read_bytes())
        with patch.object(
            docs,
            "public_bytes",
            side_effect=lambda name, *args: (output / "mchs" / name).read_bytes(),
        ):
            readback = docs.verify_public(COMMIT, self.source, expected_receipt)
        self.assertTrue(readback["public_deployment_verified"])
        self.assertEqual(len(readback["anonymous_readback_files_sha256"]), 11)

    def test_root_link_and_missing_asset_are_rejected(self) -> None:
        index = self.dist / "index.html"
        original = index.read_text()
        for bad in ('<a href="/governance/">Escapes</a>', f'<img src="{docs.BASE}missing.svg">'):
            with self.subTest(link=bad):
                index.write_text(original + bad)
                with self.assertRaises(ValueError):
                    docs.verify_local(self.dist, self.source, COMMIT)

    def test_canonical_donor_source_and_schema_changes_are_rejected(self) -> None:
        index = self.dist / "index.html"
        original = index.read_text()
        for invalid in (
            original.replace(docs.SITE, "https://edithatogo.github.io/mchs/"),
            original
            + '<a href="https://github.com/edithatogo/mchs/blob/master/conductor/index.md">Old source</a>',
        ):
            index.write_text(invalid)
            with self.assertRaises(ValueError):
                docs.verify_local(self.dist, self.source, COMMIT)
        index.write_text(original)
        (self.dist / docs.SCHEMA).write_text("changed schema identifier")
        with self.assertRaises(ValueError):
            docs.verify_local(self.dist, self.source, COMMIT)

    def test_symlink_and_recursive_staging_are_rejected(self) -> None:
        link = self.root / "linked"
        link.symlink_to(self.dist, target_is_directory=True)
        for destination in (link / "pages", self.dist / "pages"):
            with self.subTest(path=destination):
                with self.assertRaises(ValueError):
                    docs.stage(self.dist, self.source, destination, COMMIT)
        (self.dist / "linked.js").symlink_to(self.dist / "_astro/app.js")
        with self.assertRaises(ValueError):
            docs.verify_local(self.dist, self.source, COMMIT)

    def test_public_wrong_revision_and_corrupt_bytes_are_rejected(self) -> None:
        output = self.root / "pages"
        docs.stage(self.dist, self.source, output, COMMIT)
        expected_receipt = docs.digest((output / "mchs" / docs.RECEIPT_NAME).read_bytes())
        with patch.object(
            docs,
            "public_bytes",
            side_effect=lambda name, *args: (output / "mchs" / name).read_bytes(),
        ):
            with self.assertRaises(ValueError):
                docs.verify_public("b" * 40, self.source, expected_receipt)
            (output / "mchs/_astro/app.js").write_text("corrupt")
            with self.assertRaises(ValueError):
                docs.verify_public(COMMIT, self.source, expected_receipt)

    def test_public_manifest_path_escape_is_rejected(self) -> None:
        output = self.root / "pages"
        receipt = docs.stage(self.dist, self.source, output, COMMIT)
        for invalid in ("../outside", "/outside", "a/%2e%2e/outside", "a\\outside"):
            receipt["files_sha256"][invalid] = "0" * 64
            expected_receipt = docs.digest(json.dumps(receipt).encode())
            with patch.object(docs, "public_bytes", return_value=json.dumps(receipt).encode()):
                with self.assertRaises(ValueError):
                    docs.verify_public(COMMIT, self.source, expected_receipt)
            del receipt["files_sha256"][invalid]

    def test_self_consistent_substituted_public_receipt_is_rejected(self) -> None:
        output = self.root / "pages"
        receipt = docs.stage(self.dist, self.source, output, COMMIT)
        receipt_file = output / "mchs" / docs.RECEIPT_NAME
        expected_receipt = docs.digest(receipt_file.read_bytes())
        replaced = output / "mchs/index.html"
        replaced.write_text("substituted page with unchanged source commit claim")
        receipt["files_sha256"]["index.html"] = docs.digest(replaced.read_bytes())
        receipt_file.write_text(json.dumps(receipt, indent=2) + "\n")
        with patch.object(
            docs,
            "public_bytes",
            side_effect=lambda name, *args: (output / "mchs" / name).read_bytes(),
        ):
            with self.assertRaisesRegex(ValueError, "trusted build job"):
                docs.verify_public(COMMIT, self.source, expected_receipt)


if __name__ == "__main__":
    unittest.main()
