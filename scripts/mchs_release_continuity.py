#!/usr/bin/env python3
"""Recover the fixed historical MCHS assets and qualify their public successor.

Only the dedicated, main-branch workflow may create or publish releases. There
is no repository, tag, asset, arbitrary command, or credential input surface.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "conductor/tracks/mchs_repository_migration_20261212"
PLAN = TRACK / "continuity/release-mirror-plan.json"
RECOVERY = TRACK / "inventory/release-recovery.json"
REFS = TRACK / "inventory/refs-and-history.json"
REPOSITORY = "edithatogo/dapane"
TAGS = {
    "nwau-c-abi-v0.1.0",
    "language-interop-v0.1.0",
    "v0.2.2",
    "v0.2.1",
    "v0.2.0",
}


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def load_plan() -> dict:
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    recovered = json.loads(RECOVERY.read_text(encoding="utf-8"))
    refs = json.loads(REFS.read_text(encoding="utf-8"))
    source_tags = {
        item["source_ref"].removeprefix("refs/tags/"): item
        for item in refs["refs"]
        if item["source_ref"].startswith("refs/tags/")
    }
    if (
        plan["schema_version"] != 1
        or plan["source_repository"] != "edithatogo/mchs"
        or plan["target_repository"] != REPOSITORY
        or len(plan["releases"]) != 5
        or {release["source_tag"] for release in plan["releases"]} != TAGS
        or plan["source_inventory_commit"] != recovered["source_commit"]
        or plan["source_inventory_commit"] != refs["source_commit"]
        or plan["asset_count"] != 16
        or plan["asset_bytes"] != 879934
    ):
        raise ValueError("Unexpected historical-release plan")
    expected = {
        (asset["release"], asset["asset"]): (
            asset["actual_bytes"],
            asset["actual_sha256"],
            asset["url"],
        )
        for asset in recovered["assets"]
    }
    observed = {}
    for release in plan["releases"]:
        tag = release["source_tag"]
        if (
            release["source_tag_object"] != source_tags[tag]["object_sha"]
            or release["source_commit"] != source_tags[tag]["commit_sha"]
            or release["target_title"] != f"MCHS historical recovery: {tag}"
        ):
            raise ValueError("Historical release provenance differs from the pinned refs")
        if release["target_tag"] != f"mchs-legacy-{tag}":
            raise ValueError("Unexpected successor tag")
        for asset in release["assets"]:
            name = asset["name"]
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]*", name):
                raise ValueError("Unsafe historical asset name")
            key = (tag, name)
            if key in observed:
                raise ValueError("Duplicate historical asset")
            observed[key] = (asset["bytes"], asset["sha256"], asset["source_url"])
            source = f"https://github.com/edithatogo/mchs/releases/download/{tag}/{name}"
            target = (
                f"https://github.com/{REPOSITORY}/releases/download/{release['target_tag']}/{name}"
            )
            if asset["source_url"] != source or asset["target_url"] != target:
                raise ValueError("Unexpected historical asset URL")
    if observed != expected or len(observed) != 16:
        raise ValueError("Mirror plan differs from the verified 16-asset inventory")
    if sum(value[0] for value in observed.values()) != 879934:
        raise ValueError("Historical asset byte count differs")
    return plan


def verify_bytes(content: bytes, asset: dict) -> None:
    if len(content) != asset["bytes"] or digest(content) != asset["sha256"]:
        raise ValueError(f"Historical asset integrity failed: {asset['name']}")


def download(asset: dict, url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "dapane-mchs-continuity/1"})
    with urlopen(request, timeout=45) as response:
        final = urlparse(response.url)
        if final.scheme != "https" or not (
            final.hostname == "github.com"
            or (final.hostname or "").endswith(".githubusercontent.com")
        ):
            raise ValueError("Unexpected historical asset redirect host")
        content = response.read(asset["bytes"] + 1)
    verify_bytes(content, asset)
    return content


def output_directory(path: Path) -> Path:
    absolute = path.absolute()
    if any(component.is_symlink() for component in (absolute, *absolute.parents)):
        raise ValueError("Continuity output must not contain symlink components")
    absolute.mkdir(parents=True, exist_ok=True)
    return absolute.resolve()


def recover(plan: dict, output: Path, existing: Path | None = None) -> list[dict]:
    output = output_directory(output)
    results = []
    for release in plan["releases"]:
        directory = output / release["target_tag"]
        if directory.is_symlink() or not directory.resolve().is_relative_to(output):
            raise ValueError("Historical release directory escapes the output root")
        directory.mkdir(parents=True, exist_ok=True)
        for asset in release["assets"]:
            destination = directory / asset["name"]
            if destination.is_symlink():
                raise ValueError("Asset output must not be a symlink")
            if destination.exists():
                content = destination.read_bytes()
            elif existing is not None:
                content = (existing / release["source_tag"] / asset["name"]).read_bytes()
            else:
                content = download(asset, asset["source_url"])
            verify_bytes(content, asset)
            if not destination.exists():
                with destination.open("xb") as stream:
                    stream.write(content)
            results.append(
                {"tag": release["target_tag"], "name": asset["name"], "sha256": digest(content)}
            )
    return results


def gh(*arguments: str) -> str:
    completed = subprocess.run(
        ["gh", *arguments], cwd=ROOT, check=False, capture_output=True, text=True
    )
    if completed.returncode:
        # Never echo CLI credentials, response bodies or signed asset URLs.
        raise RuntimeError("GitHub release operation failed; inspect the authenticated workflow")
    return completed.stdout


def all_releases() -> dict[str, dict]:
    pages = json.loads(gh("api", "--paginate", "--slurp", f"repos/{REPOSITORY}/releases"))
    result = {}
    for page in pages:
        for release in page:
            if release["tag_name"] in result:
                raise ValueError("Duplicate GitHub release tag")
            result[release["tag_name"]] = release
    return result


def readback_release(
    tag: str, *, asset_names: set[str] | None = None, published: bool = False
) -> dict:
    """Wait briefly for a completed mutation to appear; never repeat a write."""
    for delay in (0, 1, 2, 4, 8):
        if delay:
            time.sleep(delay)
        actual = all_releases().get(tag)
        if actual is None:
            continue
        if asset_names is not None:
            names = [asset["name"] for asset in actual["assets"]]
            if len(set(names)) != len(names) or not set(names) <= asset_names:
                raise ValueError("Unexpected or duplicate assets on historical mirror")
            if set(names) != asset_names:
                continue
        if published and actual["draft"]:
            continue
        return actual
    raise RuntimeError("Release metadata did not converge within the bounded readback window")


def workflow_guard() -> str:
    if (
        os.environ.get("GITHUB_REPOSITORY") != REPOSITORY
        or os.environ.get("GITHUB_REF") != "refs/heads/main"
        or os.environ.get("GITHUB_EVENT_NAME") != "workflow_dispatch"
        or os.environ.get("GITHUB_WORKFLOW") != "MCHS historical release continuity"
    ):
        raise ValueError("Release mutations require the dedicated main-branch workflow")
    receiving_sha = os.environ.get("GITHUB_SHA", "")
    if not re.fullmatch(r"[0-9a-f]{40}", receiving_sha):
        raise ValueError("Missing exact receiving commit")
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if head != receiving_sha:
        raise ValueError("Workflow checkout differs from the dispatched commit")
    if subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT):
        raise ValueError("Release workflow source has tracked modifications")
    return receiving_sha


def notes(release: dict, receiving_sha: str) -> str:
    rows = "\n".join(
        f"| `{asset['name']}` | {asset['bytes']} | `{asset['sha256']}` |"
        for asset in release["assets"]
    )
    return f"""# MCHS historical release recovery

This preserves the exact original assets from
https://github.com/edithatogo/mchs/releases/tag/{release["source_tag"]}.
It is a repository continuity copy, not a newly built or newly qualified package.

Original tag: `{release["source_tag"]}`
Original tag object: `{release["source_tag_object"]}`
Original source commit: `{release["source_commit"]}`
Receiving commit: `{receiving_sha}`
Evidence manifest SHA-256: `{digest(PLAN.read_bytes())}`

| Original filename | Bytes | SHA-256 |
| --- | ---: | --- |
{rows}

No original asset bytes or embedded notices were changed. Historical Python
packages retain their MIT licence. The wrapper ZIPs have no embedded licence
file; their original source notices remain available under
https://github.com/edithatogo/dapane/tree/main/providers/mchs.
The C-ABI source archives retain the historical MIT root licence and Apache-2.0
Rust manifest declarations. Their discrepancy is preserved in MCHS issue #432;
this recovery neither relicenses code nor qualifies a new native binary release.

The automatically generated GitHub source ZIP/tar below corresponds to the
receiving repository commit. It is not the original donor source tree. Original
source identities, history recovery and support boundaries are recorded at
https://github.com/edithatogo/dapane/blob/main/docs/mchs/continuity.md.

These historical packages retain their original limitations, dependency state
and validation scope. Current installation and support guidance starts at
https://github.com/edithatogo/dapane/blob/main/docs/mchs/index.md.
"""


def verify_release_metadata(actual: dict, release: dict) -> str:
    target = actual["target_commitish"]
    if not re.fullmatch(r"[0-9a-f]{40}", target):
        raise ValueError("Historical mirror must target an exact receiving commit")
    subprocess.run(["git", "merge-base", "--is-ancestor", target, "HEAD"], cwd=ROOT, check=True)
    original_plan = subprocess.check_output(
        ["git", "show", f"{target}:{PLAN.relative_to(ROOT).as_posix()}"], cwd=ROOT
    )
    if digest(original_plan) != digest(PLAN.read_bytes()):
        raise ValueError("Prepared draft and current manifest differ")
    if actual["body"] != notes(release, target) or actual["name"] != release["target_title"]:
        raise ValueError("Existing release has different provenance or title; no overwrite")
    expected_names = {asset["name"] for asset in release["assets"]}
    actual_names = [asset["name"] for asset in actual["assets"]]
    if len(set(actual_names)) != len(actual_names) or not set(actual_names) <= expected_names:
        raise ValueError("Unexpected or duplicate assets on historical mirror")
    # An existing tag may never be moved. Drafts may not have a tag yet.
    refs = json.loads(
        gh("api", f"repos/{REPOSITORY}/git/matching-refs/tags/{release['target_tag']}")
    )
    matching = [item for item in refs if item["ref"] == f"refs/tags/{release['target_tag']}"]
    if not actual["draft"] and not matching:
        raise ValueError("Published historical release is missing its expected tag")
    if matching and (
        len(matching) != 1
        or matching[0]["object"]["type"] != "commit"
        or matching[0]["object"]["sha"] != target
    ):
        raise ValueError("Existing historical tag differs; tag rewrites are prohibited")
    return target


def verify_uploaded_assets(actual: dict, release: dict) -> None:
    if {asset["name"] for asset in actual["assets"]} != {
        asset["name"] for asset in release["assets"]
    }:
        raise ValueError("Historical mirror asset set is incomplete")
    metadata = {asset["name"]: asset for asset in actual["assets"]}
    with tempfile.TemporaryDirectory(prefix="mchs-release-readback-") as directory:
        for asset in release["assets"]:
            if metadata[asset["name"]]["size"] != asset["bytes"]:
                raise ValueError("Uploaded historical asset size differs")
            gh(
                "release",
                "download",
                release["target_tag"],
                "--repo",
                REPOSITORY,
                "--pattern",
                asset["name"],
                "--dir",
                directory,
            )
            verify_bytes((Path(directory) / asset["name"]).read_bytes(), asset)


def stage_drafts(plan: dict, output: Path, receiving_sha: str) -> list[dict]:
    recover(plan, output)
    observed = all_releases()
    for release in plan["releases"]:
        tag = release["target_tag"]
        if tag not in observed:
            existing_tags = json.loads(
                gh("api", f"repos/{REPOSITORY}/git/matching-refs/tags/{tag}")
            )
            if any(item["ref"] == f"refs/tags/{tag}" for item in existing_tags):
                raise ValueError("A tag exists without the expected release; no overwrite")
            body = output / tag / "recovery-notes.md"
            body.write_text(notes(release, receiving_sha), encoding="utf-8")
            gh(
                "release",
                "create",
                tag,
                "--repo",
                REPOSITORY,
                "--target",
                receiving_sha,
                "--draft",
                "--title",
                release["target_title"],
                "--notes-file",
                str(body),
            )
            actual = readback_release(tag)
        else:
            actual = observed[tag]
        verify_release_metadata(actual, release)
        present = {asset["name"] for asset in actual["assets"]}
        for asset in release["assets"]:
            if asset["name"] not in present:
                if not actual["draft"]:
                    raise ValueError("Published release is incomplete; it will not be modified")
                gh(
                    "release",
                    "upload",
                    tag,
                    str(output / tag / asset["name"]),
                    "--repo",
                    REPOSITORY,
                )
        actual = readback_release(tag, asset_names={asset["name"] for asset in release["assets"]})
        verify_release_metadata(actual, release)
        verify_uploaded_assets(actual, release)
    return release_state(plan)


def release_state(plan: dict, *, published: bool = False) -> list[dict]:
    results = []
    for release in plan["releases"]:
        actual = readback_release(release["target_tag"], published=published)
        verify_release_metadata(actual, release)
        results.append(
            {
                "tag": release["target_tag"],
                "release_id": actual["id"],
                "draft": actual["draft"],
                "receiving_commit": actual["target_commitish"],
            }
        )
    return results


def publish_verified(plan: dict) -> list[dict]:
    observed = all_releases()
    # Verify every prepared release before publishing any of them.
    for release in plan["releases"]:
        actual = observed[release["target_tag"]]
        verify_release_metadata(actual, release)
        verify_uploaded_assets(actual, release)
    for release in plan["releases"]:
        tag = release["target_tag"]
        if observed[tag]["draft"]:
            gh("release", "edit", tag, "--repo", REPOSITORY, "--draft=false", "--latest=false")
    return release_state(plan, published=True)


def verify_public(plan: dict) -> list[dict]:
    """Read every successor without an Authorization header or GH token use."""
    results = []
    for release in plan["releases"]:
        for asset in release["assets"]:
            content = download(asset, asset["target_url"])
            results.append(
                {
                    "url": asset["target_url"],
                    "bytes": len(content),
                    "sha256": digest(content),
                    "anonymous_readback_verified": True,
                }
            )
    return results


def activate_recipes(plan: dict) -> list[dict]:
    release = next(item for item in plan["releases"] if item["source_tag"] == "nwau-c-abi-v0.1.0")
    asset = next(
        item for item in release["assets"] if item["name"] == "nwau-c-abi-0.1.0-source-r2.tar.gz"
    )
    paths = (
        ROOT / "providers/mchs/packaging/conan/conandata.yml",
        ROOT / "providers/mchs/packaging/vcpkg/ports/nwau-c-abi/portfile.cmake",
    )
    pending = []
    for path in paths:
        original = path.read_text(encoding="utf-8")
        checksum = (
            asset["sha256"]
            if path.name == "conandata.yml"
            else "eda962cc2f2569f87b8c21f600e3f5abce0c46f98bf587b410e42d72c5ffe73ec717d6bc3a78ffa4009cf6c0f07edd532a86ddf54cf1eb5199c555980ddddabc"
        )
        if original.count(checksum) != 1:
            raise ValueError("Recipe checksum differs from the verified historical archive")
        if original.count(asset["source_url"]) == 1 and asset["target_url"] not in original:
            updated = original.replace(asset["source_url"], asset["target_url"])
        elif original.count(asset["target_url"]) == 1 and asset["source_url"] not in original:
            updated = original
        else:
            raise ValueError("Recipe URL differs from the reviewed historical recipe")
        pending.append((path, original, updated))
    changes = []
    for path, original, updated in pending:
        path.write_text(updated, encoding="utf-8")
        changes.append(
            {
                "path": path.relative_to(ROOT).as_posix(),
                "before_sha256": digest(original.encode()),
                "after_sha256": digest(updated.encode()),
                "download_checksums_unchanged": True,
            }
        )
    return changes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action",
        choices=(
            "recover",
            "stage-drafts",
            "publish-verified",
            "verify-public",
            "activate-recipes",
        ),
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--existing-recovery", type=Path)
    args = parser.parse_args()
    plan = load_plan()
    args.output = output_directory(args.output)
    receipt = {
        "schema_version": 1,
        "action": args.action,
        "manifest_sha256": digest(PLAN.read_bytes()),
        "asset_count": 16,
        "public_successor_verified": False,
        "native_build_or_promotion": False,
    }
    if args.action == "recover":
        receipt["assets"] = recover(plan, args.output, args.existing_recovery)
    elif args.action == "stage-drafts":
        receipt["releases"] = stage_drafts(plan, args.output, workflow_guard())
    elif args.action == "publish-verified":
        workflow_guard()
        receipt["releases"] = publish_verified(plan)
        receipt["assets"] = verify_public(plan)
        receipt["public_successor_verified"] = True
    else:
        receipt["assets"] = verify_public(plan)
        receipt["public_successor_verified"] = True
        if args.action == "activate-recipes":
            receipt["recipe_changes"] = activate_recipes(plan)
    (args.output / "receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "action": args.action,
                "assets": 16,
                "public_successor_verified": receipt["public_successor_verified"],
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
