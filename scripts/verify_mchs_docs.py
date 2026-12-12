#!/usr/bin/env python3
"""Verify and stage the fixed MCHS Pages namespace, then check public readback."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

SITE = "https://edithatogo.github.io/dapane/mchs/"
BASE = "/dapane/mchs/"
RECEIPT_NAME = "migration-build.json"
SCHEMA = "contracts/public-calculator-contract.v1.schema.json"
REQUIRED = (
    "index.html",
    "2025/index.html",
    "2026/index.html",
    "reference/calculators/index.html",
    "governance/source-archive/index.html",
    "tutorials/cli-file-interop/index.html",
    SCHEMA,
    "sitemap-index.xml",
    "pagefind/pagefind.js",
)
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "providers/mchs/docs-site"
OLD_CURRENT_SOURCE = re.compile(
    r"https://github\.com/edithatogo/(?:mchs|microcosting_healthservices)/blob/master/"
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_relative(value: str) -> str:
    if (
        not value
        or value.startswith("/")
        or "\\" in value
        or any(part in {"", ".", ".."} for part in value.split("/"))
        or any(character in value for character in "?#%\r\n")
    ):
        raise ValueError("Unsafe documentation artifact path")
    return value


def reject_symlinks(path: Path) -> None:
    for candidate in (path, *path.parents):
        if candidate.is_symlink():
            raise ValueError("Documentation paths must not contain symlinks")


def file_for_url(url: str) -> str:
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.netloc != "edithatogo.github.io":
        raise ValueError("Unexpected documentation origin")
    pathname = unquote(parts.path)
    if not pathname.startswith(BASE):
        raise ValueError("Documentation link escapes the receiving namespace")
    relative = pathname[len(BASE) :]
    if not relative or relative.endswith("/"):
        relative += "index.html"
    return safe_relative(relative)


def page_url(path: str) -> str:
    if path.endswith("index.html"):
        path = path[: -len("index.html")]
    return SITE + path


class Links(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self.canonicals: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "link" and attributes.get("rel") == "canonical":
            self.canonicals.append(attributes.get("href") or "")
        for name in ("href", "src"):
            value = attributes.get(name)
            if value:
                self.links.append((tag, value))


def verify_local(dist: Path, source: Path, commit: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("An exact receiving commit is required")
    reject_symlinks(dist)
    reject_symlinks(source)
    files: dict[str, str] = {}
    for path in sorted(dist.rglob("*")):
        reject_symlinks(path)
        if path.is_file():
            relative = safe_relative(path.relative_to(dist).as_posix())
            files[relative] = digest(path.read_bytes())
    if not set(REQUIRED).issubset(files):
        raise ValueError("Required MCHS documentation routes or search assets are absent")
    if files[SCHEMA] != digest((source / "public" / SCHEMA).read_bytes()):
        raise ValueError("The versioned public schema changed during rendering")
    html_count = local_link_count = 0
    for name in files:
        if not name.endswith(".html"):
            continue
        html_count += 1
        markup = (dist / name).read_text(encoding="utf-8")
        if OLD_CURRENT_SOURCE.search(markup):
            raise ValueError("Rendered current source links still depend on the donor")
        parser = Links()
        parser.feed(markup)
        expected = SITE + "404/" if name == "404.html" else page_url(name)
        if parser.canonicals != [expected]:
            raise ValueError(f"Unexpected canonical route: {name}")
        for _tag, link in parser.links:
            parsed = urlsplit(link)
            if parsed.scheme and parsed.scheme not in {"http", "https"}:
                continue
            if parsed.netloc and parsed.netloc != "edithatogo.github.io":
                continue
            target = urljoin(page_url(name), link)
            target_file = file_for_url(target)
            if name == "404.html" and link == expected:
                continue  # Astro's error-page canonical is not a separate route.
            if target_file not in files:
                raise ValueError(f"Missing rendered target from {name}: {target_file}")
            local_link_count += 1
    return {
        "schema_version": 1,
        "state": "verified_local_build",
        "site": SITE,
        "source_commit": commit,
        "html_pages": html_count,
        "verified_local_links": local_link_count,
        "file_count": len(files),
        "files_sha256": files,
        "public_deployment_verified": False,
    }


def stage(dist: Path, source: Path, output: Path, commit: str) -> dict:
    reject_symlinks(output)
    if output.exists():
        raise ValueError("Staging destination must be new")
    if output.resolve().is_relative_to(dist.resolve()):
        raise ValueError("Staging destination must be outside the build directory")
    receipt = verify_local(dist, source, commit)
    shutil.copytree(dist, output / "mchs")
    (output / "mchs" / RECEIPT_NAME).write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )
    return receipt


def public_bytes(path: str, limit: int = 10_000_000) -> bytes:
    safe_relative(path)
    url = page_url(path)
    request = Request(url, headers={"User-Agent": "dapane-mchs-docs-readback"})
    with urlopen(request, timeout=20) as response:
        if response.status != 200 or response.url != url:
            raise ValueError("Unexpected public Pages response or redirect")
        result = response.read(limit + 1)
    if len(result) > limit:
        raise ValueError("Public Pages response exceeds the expected bound")
    return result


def verify_public(commit: str, source: Path, expected_receipt_sha256: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("An exact receiving commit is required")
    if not re.fullmatch(r"[0-9a-f]{64}", expected_receipt_sha256):
        raise ValueError("The trusted build receipt digest is required")
    receipt_bytes = public_bytes(RECEIPT_NAME, 200_000)
    if digest(receipt_bytes) != expected_receipt_sha256:
        raise ValueError("Public receipt differs from the trusted build job")
    receipt = json.loads(receipt_bytes)
    if (
        receipt.get("schema_version") != 1
        or receipt.get("state") != "verified_local_build"
        or receipt.get("site") != SITE
        or receipt.get("source_commit") != commit
    ):
        raise ValueError("Public build receipt does not identify this receiving revision")
    files = receipt.get("files_sha256", {})
    if not isinstance(files, dict) or not set(REQUIRED).issubset(files):
        raise ValueError("Public build receipt is incomplete")
    for name, value in files.items():
        safe_relative(name)
        if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
            raise ValueError("Invalid public artifact digest")
    if files[SCHEMA] != digest((source / "public" / SCHEMA).read_bytes()):
        raise ValueError("Public schema digest differs from this receiving source")
    samples = set(REQUIRED)
    for extension in (".css", ".js"):
        candidates = sorted(
            name for name in files if name.startswith("_astro/") and name.endswith(extension)
        )
        if not candidates:
            raise ValueError("Public receipt omits rendered runtime assets")
        samples.add(candidates[0])
    checked = {}
    for name in sorted(samples):
        actual = digest(public_bytes(name))
        if actual != files[name]:
            raise ValueError(f"Public Pages bytes differ from the verified build: {name}")
        checked[name] = actual
    return {
        "schema_version": 1,
        "state": "verified_public_readback",
        "site": SITE,
        "source_commit": commit,
        "public_build_receipt_sha256": digest(receipt_bytes),
        "anonymous_readback_files_sha256": checked,
        "public_deployment_verified": True,
        "scope": "Representative guides, versions, schema, search, stylesheet and JavaScript; not clinical validation.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("stage", "verify-public"))
    parser.add_argument("--commit", required=True)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--dist", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--expected-receipt-sha256")
    args = parser.parse_args()
    if args.action == "stage":
        if args.dist is None or args.output is None:
            parser.error("stage requires --dist and --output")
        result = stage(args.dist, args.source, args.output, args.commit)
    else:
        if args.expected_receipt_sha256 is None:
            parser.error("verify-public requires --expected-receipt-sha256 from the trusted build")
        result = verify_public(args.commit, args.source, args.expected_receipt_sha256)
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    # Structured evidence is retained in the receipt; logs need only completion.
    if args.action == "stage":
        print("MCHS documentation artifact verified and staged.")
    else:
        print("MCHS documentation publication verified.")


if __name__ == "__main__":
    main()
