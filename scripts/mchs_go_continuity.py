#!/usr/bin/env python3
"""Qualify and publish only the fixed receiving MCHS Go module identity."""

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
from urllib.parse import quote
from urllib.request import Request, urlopen

from mchs_release_continuity import (
    REPOSITORY,
    ROOT,
    all_releases,
    gh,
    readback_release,
    workflow_guard,
)

MODULE = "github.com/edithatogo/dapane/providers/mchs/bindings/go"
DIRECTORY = "providers/mchs/bindings/go"
TAG = "providers/mchs/bindings/go/v0.1.0"
TITLE = "MCHS Go module source handoff v0.1.0"


def verify_module_license(module_directory: Path) -> str:
    expected = (ROOT / "providers/mchs/LICENSE").read_bytes()
    if (module_directory / "LICENSE").read_bytes() != expected:
        raise ValueError("Go module must retain the original provider MIT licence")
    return hashlib.sha256(expected).hexdigest()


def qualify(revision: str) -> dict:
    """Exercise a public module with an empty cache and no GitHub credentials."""
    if revision != "v0.1.0" and not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Unexpected receiving Go revision")
    with tempfile.TemporaryDirectory(prefix="mchs-go-consumer-") as directory:
        consumer = Path(directory)
        environment = {
            key: value
            for key, value in os.environ.items()
            if key not in {"GH_TOKEN", "GITHUB_TOKEN", "GIT_ASKPASS", "SSH_ASKPASS"}
        }
        environment.update(
            {
                "GOPATH": str(consumer / "gopath"),
                "GOMODCACHE": str(consumer / "modules"),
                "GOCACHE": str(consumer / "build-cache"),
                "GOPROXY": "direct",
                "GOSUMDB": "sum.golang.org",
                "GOPRIVATE": "",
                "GONOPROXY": "",
                "GONOSUMDB": "",
                "GOWORK": "off",
                "GOTOOLCHAIN": "local",
                "GIT_TERMINAL_PROMPT": "0",
                "GIT_CONFIG_COUNT": "0",
                "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_CONFIG_SYSTEM": os.devnull,
            }
        )
        downloaded = subprocess.run(
            ["go", "mod", "download", "-json", f"{MODULE}@{revision}"],
            cwd=consumer,
            env=environment,
            check=True,
            capture_output=True,
            text=True,
        )
        module = json.loads(downloaded.stdout)
        if (
            module.get("Error")
            or module.get("Path") != MODULE
            or module.get("Origin", {}).get("URL") != "https://github.com/edithatogo/dapane"
            or not module.get("Sum")
            or not module.get("GoModSum")
        ):
            raise ValueError("Public Go module origin or checksum differs")
        origin_sha = module["Origin"]["Hash"]
        if revision != "v0.1.0" and origin_sha != revision:
            raise ValueError("Downloaded Go source differs from receiving commit")
        module_directory = Path(module["Dir"])
        if not module_directory.resolve().is_relative_to(consumer.resolve()):
            raise ValueError("Go consumer used source outside its fresh cache")
        if (module_directory / "go.mod").read_text(encoding="utf-8").splitlines()[
            0
        ] != f"module {MODULE}":
            raise ValueError("Receiving go.mod declares a different module identity")
        license_sha256 = verify_module_license(module_directory)
        listed = subprocess.run(
            ["go", "list", "-m", "-json", f"{MODULE}@{revision}"],
            cwd=consumer,
            env=environment,
            check=True,
            capture_output=True,
            text=True,
        )
        module_list = json.loads(listed.stdout)
        if module_list.get("Path") != MODULE or module_list.get("Version") != module["Version"]:
            raise ValueError("Anonymous Go module readback differs")
        subprocess.run(["go", "test", "./..."], cwd=module_directory, env=environment, check=True)
        executable = consumer / "mchsbind"
        subprocess.run(
            ["go", "build", "-o", str(executable), "./cmd/mchsbind"],
            cwd=module_directory,
            env=environment,
            check=True,
        )
        fixture = {
            "name": "synthetic-continuity",
            "sheets": [
                {"name": "Synthetic", "cells": [{"ref": "A1", "type": "number", "number": 2}]}
            ],
        }
        workbook = consumer / "synthetic.json"
        subprocess.run(
            [str(executable), "save", "--path", str(workbook)],
            input=json.dumps(fixture),
            cwd=consumer,
            env=environment,
            check=True,
            text=True,
            capture_output=True,
        )
        loaded = subprocess.run(
            [str(executable), "load", "--path", str(workbook)],
            cwd=consumer,
            env=environment,
            check=True,
            capture_output=True,
            text=True,
        )
        if json.loads(loaded.stdout) != fixture:
            raise ValueError("Public Go consumer changed the synthetic workbook")
    return {
        "module": MODULE,
        "revision": revision,
        "resolved_version": module["Version"],
        "source_commit": origin_sha,
        "module_sum": module["Sum"],
        "go_mod_sum": module["GoModSum"],
        "fresh_public_download": True,
        "anonymous_go_list_verified": True,
        "exact_go_mod_identity_verified": True,
        "original_provider_license_sha256": license_sha256,
        "module_tests_passed": True,
        "synthetic_cli_roundtrip_passed": True,
        "native_calculator_qualification": False,
    }


def notes(receiving_sha: str) -> str:
    return f"""# MCHS Go module repository handoff

Module: `{MODULE}`
Tag: `{TAG}`
Receiving commit: `{receiving_sha}`

This retains the existing prototype wrapper and CLI under the receiving module
identity. It transfers typed envelopes and spreadsheet-shaped JSON and can call
a separately configured service; it does not implement or qualify calculator
formulae. The original donor module identity and tag remain historical.
No native calculator, new ABI or platform binary is published by this handoff.

Migration guidance: https://github.com/edithatogo/dapane/blob/main/docs/mchs/continuity.md
"""


def public_metadata(path: str) -> dict | list:
    request = Request(
        f"https://api.github.com/repos/{REPOSITORY}/{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "dapane-mchs-continuity/1"},
    )
    with urlopen(request, timeout=45) as response:
        content = response.read(1024 * 1024 + 1)
    if len(content) > 1024 * 1024:
        raise ValueError("Unexpectedly large Go release metadata")
    return json.loads(content)


def tag_refs() -> list[dict]:
    refs = public_metadata(f"git/matching-refs/tags/{quote(TAG, safe='')}")
    return [item for item in refs if item["ref"] == f"refs/tags/{TAG}"]


def verify_release(actual: dict) -> str:
    target = actual["target_commitish"]
    if not re.fullmatch(r"[0-9a-f]{40}", target):
        raise ValueError("Go release must target an exact receiving commit")
    subprocess.run(["git", "merge-base", "--is-ancestor", target, "HEAD"], cwd=ROOT, check=True)
    trees = [
        subprocess.check_output(["git", "rev-parse", f"{commit}:{DIRECTORY}"], cwd=ROOT)
        for commit in (target, "HEAD")
    ]
    if (
        trees[0] != trees[1]
        or actual["body"] != notes(target)
        or actual["name"] != TITLE
        or actual["assets"]
        or not actual["prerelease"]
    ):
        raise ValueError("Prepared Go source, provenance or asset scope differs")
    matching = tag_refs()
    if not actual["draft"] and not matching:
        # Publication can become visible before its tag reaches anonymous reads.
        # Retry only absence; any visible ref must pass the unchanged checks below.
        for delay in (1, 2, 4, 8):
            time.sleep(delay)
            matching = tag_refs()
            if matching:
                break
    if not actual["draft"] and not matching:
        raise ValueError("Published Go release is missing its expected tag")
    if matching and (
        len(matching) != 1
        or matching[0]["object"]["type"] != "commit"
        or matching[0]["object"]["sha"] != target
    ):
        raise ValueError("Existing Go tag differs; no tag rewrite")
    return target


def handoff(action: str, output: Path) -> dict:
    if action == "verify-go-module":
        actual = public_metadata(f"releases/tags/{quote(TAG, safe='')}")
        if actual["draft"]:
            raise ValueError("Receiving Go module release is not public")
        target = verify_release(actual)
        qualification = qualify("v0.1.0")
        if qualification["source_commit"] != target:
            raise ValueError("Public Go tag resolved to a different source commit")
        return {"qualification": qualification, "public_tag_verified": True}
    receiving_sha = workflow_guard()
    observed = all_releases()
    qualification = None
    if action == "stage-go-module" and TAG not in observed:
        qualification = qualify(receiving_sha)
        if tag_refs():
            raise ValueError("Go tag exists without expected release; no overwrite")
        body = output / "go-module-notes.md"
        body.write_text(notes(receiving_sha), encoding="utf-8")
        gh(
            "release",
            "create",
            TAG,
            "--repo",
            REPOSITORY,
            "--target",
            receiving_sha,
            "--draft",
            "--prerelease",
            "--title",
            TITLE,
            "--notes-file",
            str(body),
        )
        actual = readback_release(TAG)
    else:
        actual = observed[TAG]
    target = verify_release(actual)
    if qualification is None:
        qualification = qualify(target)
    if action == "publish-go-module":
        if actual["draft"]:
            gh("release", "edit", TAG, "--repo", REPOSITORY, "--draft=false", "--latest=false")
            actual = readback_release(TAG, published=True)
            if verify_release(actual) != target:
                raise ValueError("Published Go release changed its prepared source commit")
        qualification = qualify("v0.1.0")
        if qualification["source_commit"] != target:
            raise ValueError("Published Go tag resolved to a different source commit")
    return {
        "tag": TAG,
        "release_id": actual["id"],
        "qualification": qualification,
        "public_tag_verified": action == "publish-go-module",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action", choices=("stage-go-module", "publish-go-module", "verify-go-module")
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    receipt = {"schema_version": 1, "action": args.action, **handoff(args.action, args.output)}
    (args.output / "receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(receipt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
