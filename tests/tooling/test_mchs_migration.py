"""Tampering and completeness regressions for the MCHS import ledger."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[2] / "scripts/verify_mchs_migration.py"
SPEC = importlib.util.spec_from_file_location("verify_mchs_migration", MODULE)
assert SPEC is not None and SPEC.loader is not None
verifier = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verifier)


class ImportIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.provider = self.root / "providers/mchs"
        self.provider.mkdir(parents=True)
        content = b"synthetic source\n"
        self.file = self.provider / "example.txt"
        self.file.write_bytes(content)
        digest = hashlib.sha256(content).hexdigest()
        blob = hashlib.sha1(b"blob 17\0" + content, usedforsecurity=False).hexdigest()
        self.data = {
            "schema_version": 1,
            "source_commit": "a" * 40,
            "destination_prefix": "providers/mchs",
            "source_entries": 1,
            "dispositions": {"imported": {"entries": 1, "bytes": len(content)}},
            "files": [
                {
                    "source_path": "example.txt",
                    "git_mode": "100644",
                    "git_object": blob,
                    "kind": "blob",
                    "size_bytes": len(content),
                    "source_sha256": digest,
                    "disposition": "imported",
                    "destination": "providers/mchs/example.txt",
                    "destination_sha256": digest,
                }
            ],
            "added_files": [],
        }
        self.manifest = self.root / "manifest.json"

    def check(self):
        self.manifest.write_text(json.dumps(self.data))
        return verifier.verify(self.root, self.manifest)

    def test_exact_copy_passes(self):
        self.assertEqual(self.check()["receiving_files_verified"], 1)

    def test_changed_bytes_are_rejected(self):
        self.file.write_text("unrecorded change")
        with self.assertRaisesRegex(ValueError, "digest differs"):
            self.check()

    def test_missing_file_is_rejected(self):
        self.file.unlink()
        with self.assertRaisesRegex(ValueError, "file coverage differs"):
            self.check()

    def test_unrecorded_file_is_rejected(self):
        (self.provider / "surprise.txt").write_text("unrecorded")
        with self.assertRaisesRegex(ValueError, "file coverage differs"):
            self.check()

    def test_changes_need_explanation(self):
        self.data["files"][0]["destination_sha256"] = "b" * 64
        with self.assertRaisesRegex(ValueError, "lacks a reason"):
            self.check()

    def test_path_escape_is_rejected(self):
        self.data["files"][0]["source_path"] = "../outside"
        with self.assertRaisesRegex(ValueError, "Unsafe manifest path"):
            self.check()

    def test_symlink_is_rejected(self):
        self.file.unlink()
        self.file.symlink_to(self.manifest)
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.check()

    def test_duplicate_json_field_is_rejected(self):
        self.manifest.write_text('{"schema_version": 1, "schema_version": 2}')
        with self.assertRaisesRegex(ValueError, "Duplicate JSON"):
            verifier.verify(self.root, self.manifest)

    def test_false_source_identity_is_rejected(self):
        self.data["files"][0]["git_object"] = "f" * 40
        with self.assertRaisesRegex(ValueError, "source Git blob"):
            self.check()

    def test_tracked_artifact_in_ignored_build_directory_is_rejected(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        target = self.provider / "target"
        target.mkdir()
        (target / "unrecorded.py").write_text("print('unrecorded')")
        subprocess.run(["git", "add", "providers"], cwd=self.root, check=True)
        with self.assertRaisesRegex(ValueError, "file coverage differs"):
            self.check()

    def test_changed_shard_is_rejected(self):
        records = self.data.pop("files")
        shard = self.root / "source.json"
        original = json.dumps(records).encode()
        self.data["file_manifests"] = [
            {"path": "source.json", "sha256": hashlib.sha256(original).hexdigest()}
        ]
        shard.write_bytes(original + b" ")
        with self.assertRaisesRegex(ValueError, "shard digest differs"):
            self.check()

    def test_provider_root_symlink_is_rejected(self):
        moved = self.root / "moved-provider"
        self.provider.rename(moved)
        self.provider.symlink_to(moved, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "root must not be a symlink"):
            self.check()


if __name__ == "__main__":
    unittest.main()
