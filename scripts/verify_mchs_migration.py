#!/usr/bin/env python3
"""Verify MCHS source disposition and the exact receiving provider files offline."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = Path("conductor/tracks/mchs_repository_migration_20261212/source-manifest.json")
PREFIX = "providers/mchs"
IGNORED_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    "target",
    "build",
    "dist",
}
DISPOSITIONS = {
    "imported",
    "external_source_archive",
    "generated_distribution",
    "donor_agent_submodule",
    "filesystem_metadata",
    "operational_evidence_retained_in_donor",
}


def relative_path(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("Invalid manifest path")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {".", "..", ""} for part in value.split("/")):
        raise ValueError(f"Unsafe manifest path: {value}")
    return path


def unique_object(pairs: list[tuple[str, object]]) -> dict:
    result: dict = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}")
        result[key] = value
    return result


def provider_files(root: Path) -> set[str]:
    provider = root / PREFIX
    if provider.is_symlink():
        raise ValueError("Provider root must not be a symlink")
    result: set[str] = set()
    pending = [provider]
    while pending:
        directory = pending.pop()
        for path in directory.iterdir():
            if path.is_symlink():
                raise ValueError(f"Unexpected provider symlink: {path.relative_to(root)}")
            if path.is_dir():
                if path.name not in IGNORED_DIRS and not path.name.endswith(".egg-info"):
                    pending.append(path)
            elif path.name != ".coverage" and not path.name.endswith(".pyc"):
                result.add(path.relative_to(root).as_posix())
    # Generated, untracked build output may be ignored during local execution,
    # but a committed artifact in such a directory must never escape coverage.
    tracked = subprocess.run(
        ["git", "ls-files", "-z", "--", PREFIX],
        cwd=root,
        capture_output=True,
        check=False,
    )
    if tracked.returncode == 0:
        for raw in tracked.stdout.split(b"\0"):
            if raw:
                path = relative_path(raw.decode("utf-8")).as_posix()
                if not path.startswith(PREFIX + "/"):
                    raise ValueError(f"Tracked provider path escapes prefix: {path}")
                result.add(path)
    return result


def verify(root: Path, manifest: Path, source_checkout: Path | None = None) -> dict:
    root = root.resolve()
    data = json.loads(manifest.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    if data["schema_version"] != 1 or data["destination_prefix"] != PREFIX:
        raise ValueError("Unsupported migration manifest")
    if "files" in data and "file_manifests" in data:
        raise ValueError("Ambiguous source inventory")
    records = data.get("files", [])
    shard_paths: set[str] = set()
    for shard in data.get("file_manifests", []):
        path = relative_path(shard["path"]).as_posix()
        if path in shard_paths:
            raise ValueError(f"Duplicate inventory shard: {path}")
        shard_paths.add(path)
        file = manifest.parent / path
        if file.is_symlink() or not file.resolve().is_relative_to(manifest.parent.resolve()):
            raise ValueError(f"Unsafe inventory shard: {path}")
        content = file.read_bytes()
        if hashlib.sha256(content).hexdigest() != shard["sha256"]:
            raise ValueError(f"Inventory shard digest differs: {path}")
        entries = json.loads(content, object_pairs_hook=unique_object)
        if not isinstance(entries, list):
            raise ValueError(f"Inventory shard must contain a list: {path}")
        records.extend(entries)
    if data["source_entries"] != len(records):
        raise ValueError("Source inventory count does not match")
    paths: set[str] = set()
    expected: dict[str, dict] = {}
    counts: Counter = Counter()
    sizes: Counter = Counter()
    changed = 0
    for entry in records:
        path = relative_path(entry["source_path"]).as_posix()
        if path in paths:
            raise ValueError(f"Duplicate source path: {path}")
        paths.add(path)
        disposition = entry["disposition"]
        if disposition not in DISPOSITIONS:
            raise ValueError(f"Unknown disposition: {disposition}")
        counts[disposition] += 1
        sizes[disposition] += entry["size_bytes"]
        destination = f"{PREFIX}/{path}"
        if disposition == "imported":
            if entry["kind"] != "blob" or entry["destination"] != destination:
                raise ValueError(f"Invalid import mapping: {path}")
            if entry["destination_sha256"] != entry["source_sha256"]:
                if not entry.get("change_reason"):
                    raise ValueError(f"Changed source lacks a reason: {path}")
                changed += 1
            expected[destination] = entry
        elif (root / destination).exists() or (root / destination).is_symlink():
            raise ValueError(f"Excluded donor material was imported: {path}")
    actual_counts = {key: {"entries": value, "bytes": sizes[key]} for key, value in counts.items()}
    if actual_counts != data["dispositions"]:
        raise ValueError("Disposition totals do not match the source ledger")
    for entry in data["added_files"]:
        path = relative_path(entry["destination"]).as_posix()
        if not path.startswith(PREFIX + "/") or path in expected:
            raise ValueError(f"Invalid or duplicate added path: {path}")
        if not entry.get("change_reason"):
            raise ValueError(f"Added file lacks a reason: {path}")
        expected[path] = entry
    actual = provider_files(root)
    missing = sorted(set(expected) - actual)
    extra = sorted(actual - set(expected))
    if missing or extra:
        raise ValueError(
            f"Provider file coverage differs: missing={missing[:8]}, extra={extra[:8]}"
        )
    for path, entry in expected.items():
        file = root / path
        for ancestor in (file, *file.parents):
            if ancestor == root:
                break
            if ancestor.is_symlink():
                raise ValueError(f"Unexpected provider symlink: {path}")
        if file.resolve().is_relative_to(root) is False:
            raise ValueError(f"Provider file escapes repository: {path}")
        content = file.read_bytes()
        if hashlib.sha256(content).hexdigest() != entry["destination_sha256"]:
            raise ValueError(f"Receiving file digest differs: {path}")
        executable = bool(file.stat().st_mode & 0o111)
        if executable != (entry["git_mode"] == "100755"):
            raise ValueError(f"Receiving executable mode differs: {path}")
        if entry.get("source_sha256") == entry["destination_sha256"]:
            blob = hashlib.sha1(
                b"blob " + str(len(content)).encode() + b"\0" + content, usedforsecurity=False
            ).hexdigest()
            if blob != entry["git_object"]:
                raise ValueError(f"Unchanged import does not match source Git blob: {path}")
    source_verified = False
    if source_checkout is not None:
        tree = subprocess.check_output(
            ["git", "rev-parse", f"{data['source_commit']}^{{tree}}"],
            cwd=source_checkout,
            text=True,
        ).strip()
        if tree != data["source_tree"]:
            raise ValueError("Donor tree differs from frozen baseline")
        raw = subprocess.check_output(
            ["git", "ls-tree", "-rz", "--full-tree", data["source_commit"]], cwd=source_checkout
        )
        tree_entries = {}
        for row in raw.split(b"\0"):
            if row:
                info, path = row.decode("utf-8").split("\t")
                mode, kind, sha = info.split()
                tree_entries[path] = (mode, kind, sha)
        recorded = {e["source_path"]: (e["git_mode"], e["kind"], e["git_object"]) for e in records}
        if recorded != tree_entries:
            raise ValueError("Source inventory differs from the pinned donor tree")
        source_verified = True
    return {
        "source_commit": data["source_commit"],
        "source_entries": len(records),
        "imported_source_files": counts["imported"],
        "changed_source_files": changed,
        "added_files": len(data["added_files"]),
        "receiving_files_verified": len(expected),
        "donor_tree_verified": source_verified,
        "scope": "source identity and coverage only; runtime, source rights and retirement require separate evidence",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--source-checkout", type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.root, args.manifest or args.root / MANIFEST, args.source_checkout)
    except (KeyError, TypeError, ValueError, OSError, subprocess.SubprocessError) as error:
        parser.exit(1, f"MCHS migration verification failed: {error}\n")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
