from __future__ import annotations

import importlib.util
import io
import json
import urllib.error
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "language_registry_external_gate_report.py"
CONTRACT = (
    ROOT
    / "contracts/language-registry-submissions"
    / "language-registry-submissions.contract.json"
)


def _module():
    spec = importlib.util.spec_from_file_location(
        "language_registry_external_gate_report", SCRIPT
    )
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_vscode_live_probe_requires_target_version_on_both_registries():
    module = _module()
    registry = {
        "id": "vscode_openvsx",
        "version": "0.1.1",
    }

    assert (
        module.vscode_target_version_visible(
            registry,
            {
                "openvsx_probe": {
                    "http_status": 200,
                    "body": '"version":"0.1.1"',
                },
                "marketplace_probe": {
                    "http_status": 200,
                    "body": '"version":"0.1.0"',
                },
            },
        )
        is False
    )

    assert (
        module.vscode_target_version_visible(
            registry,
            {
                "openvsx_probe": {
                    "http_status": 200,
                    "body": '"version":"0.1.1"',
                },
                "marketplace_probe": {
                    "http_status": 200,
                    "body": '"version":"0.1.1"',
                },
            },
        )
        is True
    )


def test_classify_uses_multi_probe_target_version_visibility():
    module = _module()
    registry = {
        "id": "vscode_openvsx",
        "current_status": "openvsx_0_1_1_verified_marketplace_republish_blocked",
        "version": "0.1.1",
        "publicationEvidence": {"type": "partial_publication_verified"},
    }

    assert (
        module.classify(registry, {"target_version_visible": True})
        == "completion_candidates"
    )
    assert (
        module.classify(registry, {"target_version_visible": False})
        == "partial_publications"
    )


def test_cran_live_probe_requires_target_version_on_public_cran_surface():
    module = _module()
    registry = {"id": "r_cran", "version": "0.1.0"}

    assert (
        module.cran_target_version_visible(
            registry,
            {
                "public_probes": {
                    "crandb": {"http_status": 404, "body": "not found"},
                    "package_page": {"http_status": 404, "body": "not found"},
                    "archive": {"http_status": 404, "body": "not found"},
                }
            },
        )
        is False
    )

    assert (
        module.cran_target_version_visible(
            registry,
            {
                "public_probes": {
                    "crandb": {"http_status": 200, "body": '"Version":"0.1.0"'},
                    "package_page": {"http_status": 404, "body": "not found"},
                    "archive": {"http_status": 404, "body": "not found"},
                }
            },
        )
        is True
    )


def test_cran_registry_contract_remains_submitted_not_published():
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    registry = next(item for item in contract["registries"] if item["id"] == "r_cran")

    assert (
        registry["current_status"] == "submitted_pending_cran_maintainer_confirmation"
    )
    assert registry["publication_claimed"] is False
    assert registry["submission_url"] == "cran-submit:344701"
    assert "dylan.mordaunt@vuw.ac.nz" in json.dumps(registry)
    assert "d.a.mordaunt@gmail.com" not in json.dumps(registry)


def test_conda_forge_live_probe_requires_target_version_in_public_metadata():
    module = _module()
    registry = {"id": "conda_forge", "package": "nwau-py", "version": "0.2.2"}

    assert (
        module.conda_target_version_visible(
            registry,
            {
                "public_probes": {
                    "anaconda_api": {"http_status": 404, "body": "not found"},
                    "anaconda_page": {"http_status": 200, "body": "nwau-py"},
                },
                "repodata_probe": {
                    "http_status": 200,
                    "package_matches": {},
                },
            },
        )
        is False
    )

    assert (
        module.conda_target_version_visible(
            registry,
            {
                "public_probes": {
                    "anaconda_api": {"http_status": 404, "body": "not found"},
                    "anaconda_page": {"http_status": 200, "body": "nwau-py"},
                },
                "repodata_probe": {
                    "http_status": 200,
                    "package_matches": {
                        "nwau-py-0.2.2-pyhd8ed1ab_0.conda": {
                            "name": "nwau-py",
                            "version": "0.2.2",
                        }
                    },
                },
            },
        )
        is True
    )


def test_conda_forge_registry_contract_remains_submitted_not_published():
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    registry = next(
        item for item in contract["registries"] if item["id"] == "conda_forge"
    )

    assert (
        registry["current_status"]
        == "submitted_checks_green_pending_conda_forge_review"
    )
    assert registry["publication_claimed"] is False
    assert registry["submission_url"].endswith("/pull/33452")
    assert registry["preparationEvidence"]["latestPublicProbe20260703"][
        "evidenceFile"
    ] == (
        "conductor/tracks/conda_forge_feedstock_submission_20260524/"
        "public_probe_20260703.json"
    )


def test_vscode_registry_contract_records_marketplace_0_1_1_completion():
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    registry = next(
        item for item in contract["registries"] if item["id"] == "vscode_openvsx"
    )

    assert registry["current_status"] == "published_verified"
    assert registry["blocker"] is None
    assert registry["publication_claimed"] is True
    assert (
        registry["publicationEvidence"]["type"]
        == "open_vsx_and_visual_studio_marketplace_publication"
    )
    assert registry["publicationEvidence"]["visualStudioMarketplaceVersion"] == "0.1.1"
    assert (
        registry["publicationEvidence"]["visualStudioMarketplaceVsixSha256"]
        == "1d20feaa22e66978d5259dfb7b83467ed803a776d3fcb101792f2f164a2807ad"
    )


SENTINEL = "SYNTHETIC_ONLY_REMOTE_VALUE"


def test_console_projection_rejects_payloads_keys_and_noninteger_statuses():
    module = _module()
    report = {
        "source": SENTINEL,
        "contractAsOf": SENTINEL,
        "groups": {
            "external_blocks": [
                {
                    "id": "python_pypi",
                    "package": SENTINEL,
                    "version": SENTINEL,
                    "status": SENTINEL,
                    "blocker": SENTINEL,
                    "submission_url": SENTINEL,
                },
                {"id": SENTINEL, "blocker": SENTINEL},
            ],
            SENTINEL: [{"id": SENTINEL}],
        },
        "liveObservations": {
            "python_pypi": {
                "target_version_visible": SENTINEL,
                "public_probe": {
                    "http_status": SENTINEL,
                    "body": SENTINEL,
                    "error": SENTINEL,
                    "message": SENTINEL,
                },
                "marketplace_probe": {"http_status": 200, "body": SENTINEL},
                "public_probes": {
                    "anaconda_api": {"http_status": True, "body": SENTINEL}
                },
                SENTINEL: {"body": SENTINEL},
            },
            SENTINEL: {"body": SENTINEL},
        },
    }
    summary = module.console_summary(report)
    assert SENTINEL not in json.dumps(summary)
    assert summary["unrecognized_registry_entries"] == 1
    item = summary["groups"]["external_blocks"][0]
    assert item == {"id": "python_pypi", "has_blocker": True, "has_submission": True}
    observation = summary["liveObservations"]["python_pypi"]
    assert observation["target_version_visible"] is None
    assert observation["probes"]["public_probe"] == {
        "http_status": None,
        "request_failed": True,
    }
    assert observation["probes"]["marketplace_probe"]["http_status"] == 200
    assert observation["probes"]["anaconda_api"]["http_status"] is None


@pytest.mark.parametrize("mode", ["text", "json", "output"])
@pytest.mark.parametrize("http_status", [200, 403])
def test_cli_keeps_raw_response_detail_only_in_explicit_artifact(
    tmp_path, monkeypatch, capsys, mode, http_status
):
    module = _module()
    contract = {
        "asOf": SENTINEL,
        "claimBoundary": {"note": SENTINEL},
        "registries": [
            {
                "id": "python_pypi",
                "package": "synthetic-package",
                "version": "0.2.2",
                "current_status": "submitted",
                "blocker": SENTINEL,
            },
        ],
    }
    contract_file = tmp_path / "contract.json"
    contract_file.write_text(json.dumps(contract))
    monkeypatch.setattr(module, "ROOT", tmp_path)
    monkeypatch.setattr(module, "CONTRACT", contract_file)
    body = json.dumps({"version": "0.2.2", "token": SENTINEL}).encode()

    class Response(io.BytesIO):
        status = 200

    def open_response(*_args, **_kwargs):
        if http_status == 403:
            raise urllib.error.HTTPError(
                "https://example.invalid/probe", 403, SENTINEL, {}, io.BytesIO(body)
            )
        return Response(body)

    monkeypatch.setattr(module.urllib.request, "urlopen", open_response)
    arguments = ["--live"]
    output = tmp_path / "explicit-report.json"
    if mode == "json":
        arguments.append("--json")
    elif mode == "output":
        arguments.extend(["--output", str(output)])
    assert module.main(arguments) == 0
    captured = capsys.readouterr()
    assert SENTINEL not in captured.out + captured.err
    group = "completion_candidates" if http_status == 200 else "submitted_review_items"
    if mode == "text":
        assert "python_pypi" in captured.out
        assert group in captured.out
    else:
        summary = json.loads(captured.out)
        assert summary["reportKind"] == "console_summary"
        assert summary["groups"][group][0]["id"] == "python_pypi"
        observation = summary["liveObservations"]["python_pypi"]
        assert observation["target_version_visible"] is (http_status == 200)
        assert observation["probes"]["public_probe"]["http_status"] == http_status
    if mode == "output":
        complete = json.loads(output.read_text())
        assert complete["contractAsOf"] == SENTINEL
        assert (
            SENTINEL
            in complete["liveObservations"]["python_pypi"]["public_probe"]["body"]
        )
        assert complete["groups"][group][0]["package"] == "synthetic-package"
    else:
        assert not output.exists()
