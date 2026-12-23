#!/usr/bin/env python3
"""Prepare and independently verify private MCHS history/source recovery.

The bundle contains unsanitised donor history and third-party raw source files.
It must remain private. This program never uploads data or changes donor refs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "conductor/tracks/mchs_repository_migration_20261212"
SOURCE_MANIFEST = TRACK / "source-manifest.json"
REF_INVENTORY = TRACK / "inventory/refs-and-history.json"
BASELINE_NAMESPACE = "refs/mchs-import-baseline/"
SOURCE_PACK_PREFIXES = ("archive/sas/", "excel_calculator/data/", "excel_calculator/archive/")
SOURCE_PACK_EXTENSIONS = {
    ".sas",
    ".sas7bdat",
    ".xlsx",
    ".xls",
    ".csv",
    ".json",
    ".yaml",
    ".yml",
    ".txt",
    ".md",
    ".egp",
}


def sha256_file(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def git(repository: Path, *arguments: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repository), *arguments], check=True, capture_output=True, text=True
    )
    return result.stdout.strip()


def safe_path(value: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if (
        not value
        or "\\" in value
        or path.is_absolute()
        or any(part in {"", ".", ".."} for part in value.split("/"))
    ):
        raise ValueError("Unsafe source recovery path")
    return path


def source_records() -> tuple[dict, list[dict]]:
    manifest = json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
    records = []
    for shard in manifest["file_manifests"]:
        path = SOURCE_MANIFEST.parent / safe_path(shard["path"])
        if path.is_symlink() or sha256_file(path) != shard["sha256"]:
            raise ValueError("Source inventory shard integrity differs")
        records.extend(json.loads(path.read_text(encoding="utf-8")))
    if len(records) != manifest["source_entries"]:
        raise ValueError("Source inventory count differs")
    paths = set()
    for record in records:
        path = safe_path(record["source_path"]).as_posix()
        if path in paths:
            raise ValueError("Duplicate source inventory path")
        paths.add(path)
        if not re.fullmatch(r"[0-9a-f]{40}", record["git_object"]):
            raise ValueError("Invalid source Git object")
    return manifest, records


def observed_refs(repository: Path) -> dict[str, str]:
    return {
        line.split(" ", 1)[0]: line.split(" ", 1)[1]
        for line in git(
            repository, "for-each-ref", "--format=%(refname) %(objectname)"
        ).splitlines()
    }


def source_pack_member(path: str) -> bool:
    candidate = safe_path(path)
    return (
        path.startswith(SOURCE_PACK_PREFIXES)
        and candidate.suffix.lower() in SOURCE_PACK_EXTENSIONS
        and not any(part.lower().startswith("scorer") for part in candidate.parts)
    )


def prepare(source: Path, bundle: Path) -> dict:
    if bundle.exists() or bundle.is_symlink():
        raise ValueError("Recovery bundle already exists; no overwrite")
    if git(source, "rev-parse", "--is-shallow-repository") != "false":
        raise ValueError("History recovery requires a full donor clone")
    inventory = json.loads(REF_INVENTORY.read_text(encoding="utf-8"))
    bundle.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="mchs-private-mirror-") as directory:
        mirror = Path(directory) / "mirror.git"
        subprocess.run(
            ["git", "clone", "--mirror", "--no-hardlinks", str(source), str(mirror)],
            check=True,
            capture_output=True,
        )
        for item in inventory["refs"]:
            if item["source_ref"] == "HEAD":
                continue
            baseline = BASELINE_NAMESPACE + item["source_ref"].removeprefix("refs/")
            if git(mirror, "rev-parse", f"{item['object_sha']}^{{commit}}") != item["commit_sha"]:
                raise ValueError("Pinned source commit differs")
            if git(mirror, "rev-parse", f"{item['commit_sha']}^{{tree}}") != item["tree_sha"]:
                raise ValueError("Pinned source tree differs")
            git(mirror, "update-ref", baseline, item["object_sha"])
        refs = observed_refs(mirror)
        git(mirror, "bundle", "create", str(bundle.resolve()), "--all")
    bundle.chmod(0o600)
    return {
        "schema_version": 1,
        "bundle_name": bundle.name,
        "bundle_bytes": bundle.stat().st_size,
        "bundle_sha256": sha256_file(bundle),
        "source_repository": "edithatogo/mchs",
        "source_inventory_commit": inventory["source_commit"],
        "ref_inventory_sha256": sha256_file(REF_INVENTORY),
        "observed_refs": refs,
        "pinned_ref_count": len(inventory["refs"]),
        "access_policy": "private; contains original operational records and raw third-party sources",
        "public_upload_permitted": False,
        "independent_restore_verified": False,
        "durable_backup_verified": False,
        "retained_donor_is_recovery_origin": True,
    }


def verify_blobs(repository: Path, records: list[dict], source_pack: Path | None) -> dict:
    if source_pack is not None:
        if source_pack.exists() or source_pack.is_symlink():
            raise ValueError("Source-pack destination must be new; no overwrite")
        source_pack.mkdir(parents=True, mode=0o700)
    blobs = [record for record in records if record["kind"] == "blob"]
    restored_count = 0
    restored_bytes = 0
    verified_bytes = 0
    process = subprocess.Popen(
        ["git", "-C", str(repository), "cat-file", "--batch"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    assert process.stdin is not None and process.stdout is not None
    try:
        for record in blobs:
            process.stdin.write((record["git_object"] + "\n").encode("ascii"))
            process.stdin.flush()
            header = process.stdout.readline().decode("ascii").strip().split()
            if header != [record["git_object"], "blob", str(record["size_bytes"])]:
                raise ValueError("Restored source object or size differs")
            destination = None
            stream = None
            if source_pack is not None and source_pack_member(record["source_path"]):
                destination = source_pack / safe_path(record["source_path"])
                destination.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
                stream = destination.open("xb")
                destination.chmod(0o600)
            checksum = hashlib.sha256()
            remaining = record["size_bytes"]
            try:
                while remaining:
                    content = process.stdout.read(min(1024 * 1024, remaining))
                    if not content:
                        raise ValueError("Restored Git object was truncated")
                    remaining -= len(content)
                    checksum.update(content)
                    if stream is not None:
                        stream.write(content)
            finally:
                if stream is not None:
                    stream.close()
            if process.stdout.read(1) != b"\n" or checksum.hexdigest() != record["source_sha256"]:
                if destination is not None:
                    destination.unlink()
                raise ValueError("Restored source byte digest differs")
            verified_bytes += record["size_bytes"]
            if destination is not None:
                restored_count += 1
                restored_bytes += record["size_bytes"]
        process.stdin.close()
        if process.wait(timeout=30) != 0:
            raise ValueError("Git source verification failed")
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()
        for channel in (process.stdin, process.stdout, process.stderr):
            if channel is not None:
                channel.close()
    return {
        "verified_source_blobs": len(blobs),
        "verified_source_bytes": verified_bytes,
        "materialised_source_pack_files": restored_count,
        "materialised_source_pack_bytes": restored_bytes,
        "source_pack_scope": list(SOURCE_PACK_PREFIXES) if source_pack is not None else [],
        "source_pack_extensions": sorted(SOURCE_PACK_EXTENSIONS),
        "scorer_models_and_runtimes_materialised": False,
        "operational_screenshots_materialised": False,
        "native_runtime_binaries_materialised": False,
    }


def verify(bundle: Path, receipt: dict, source_pack: Path | None = None) -> dict:
    if bundle.is_symlink() or sha256_file(bundle) != receipt["bundle_sha256"]:
        raise ValueError("Recovery bundle checksum differs")
    if bundle.stat().st_size != receipt["bundle_bytes"]:
        raise ValueError("Recovery bundle size differs")
    if sha256_file(REF_INVENTORY) != receipt["ref_inventory_sha256"]:
        raise ValueError("Pinned ref inventory differs from the prepared recovery")
    ref_inventory = json.loads(REF_INVENTORY.read_text(encoding="utf-8"))
    manifest, records = source_records()
    if receipt["source_inventory_commit"] != manifest["source_commit"]:
        raise ValueError("Recovery source and imported source differ")
    with tempfile.TemporaryDirectory(prefix="mchs-independent-restore-") as directory:
        restored = Path(directory) / "restored.git"
        subprocess.run(
            ["git", "clone", "--mirror", str(bundle.resolve()), str(restored)],
            check=True,
            capture_output=True,
        )
        git(restored, "fsck", "--full", "--strict")
        if observed_refs(restored) != receipt["observed_refs"]:
            raise ValueError("Restored refs differ from the prepared bundle")
        for item in ref_inventory["refs"]:
            if item["source_ref"] == "HEAD":
                continue
            baseline = BASELINE_NAMESPACE + item["source_ref"].removeprefix("refs/")
            if (
                git(restored, "rev-parse", baseline) != item["object_sha"]
                or git(restored, "rev-parse", f"{baseline}^{{commit}}") != item["commit_sha"]
                or git(restored, "rev-parse", f"{baseline}^{{tree}}") != item["tree_sha"]
            ):
                raise ValueError("Restored baseline ref, commit or tree differs")
        if (
            git(restored, "rev-parse", f"{manifest['source_commit']}^{{tree}}")
            != manifest["source_tree"]
        ):
            raise ValueError("Restored donor tree differs")
        blobs = verify_blobs(restored, records, source_pack)
    return {
        **receipt,
        **blobs,
        "independent_restore_verified": True,
        "git_fsck_full_strict_passed": True,
        "all_recorded_refs_verified": True,
        "source_manifest_sha256": sha256_file(SOURCE_MANIFEST),
        "source_pack_location_recorded_privately": source_pack is not None,
        "calculator_runtime_validation": "separate; source byte recovery does not qualify calculations",
        "submodule_objects_included": False,
        "github_native_discussions_included": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "verify"))
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--source-checkout", type=Path)
    parser.add_argument("--source-pack", type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    if args.action == "prepare":
        if args.source_checkout is None:
            parser.error("prepare requires --source-checkout")
        receipt = prepare(args.source_checkout, args.bundle)
    else:
        receipt = json.loads(args.receipt.read_text(encoding="utf-8"))
        receipt = verify(args.bundle, receipt, args.source_pack)
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "bundle_sha256": receipt["bundle_sha256"],
                "independent_restore_verified": receipt["independent_restore_verified"],
                "public_upload_permitted": False,
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
