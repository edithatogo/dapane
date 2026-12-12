from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = (
    ROOT / "power-platform" / "evidence" / "service-boundary-endpoint-template.json"
)
SCRIPT = ROOT / "scripts" / "validate_power_platform_service_boundary_endpoint.py"
PRECHECK = (
    ROOT
    / "scripts"
    / "preflight_power_platform_service_boundary_endpoint_operator_package.py"
)
OPERATOR_INPUT = (
    ROOT
    / "power-platform"
    / "evidence"
    / "examples"
    / "service-boundary-endpoint-operator-input.example.json"
)
PROBE_RESULT = (
    ROOT
    / "power-platform"
    / "evidence"
    / "examples"
    / "service-boundary-probe-result.example.json"
)


def _load_module():
    spec = importlib.util.spec_from_file_location("service_boundary_endpoint", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load_precheck_module():
    spec = importlib.util.spec_from_file_location(
        "service_boundary_preflight",
        PRECHECK,
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_service_boundary_endpoint_template_is_blocked() -> None:
    data = json.loads(TEMPLATE.read_text(encoding="utf-8"))

    assert data["status"] == "blocked_pending_real_https_endpoint"
    assert data["serviceBoundary"]["httpsBaseUrl"] is None
    assert data["serviceBoundary"]["baseUrlEnvironmentVariable"] == "mchs_api_base_url"
    assert data["claimBoundary"]["endpointConfigured"] is False
    assert data["claimBoundary"]["productionReadinessClaimed"] is False
    assert data["handoff"]["status"] == "blocked_pending_real_https_endpoint"
    assert data["handoff"]["requiredInputs"][0]["logicalName"] == "mchs_api_base_url"
    assert data["handoff"]["requiredInputs"][0]["valueStatus"] == "missing"
    assert data["handoff"]["requiredChecks"][0]["path"] == "/healthz"
    assert data["handoff"]["requiredChecks"][1]["path"] == (
        "/.well-known/mcp/server-card.json"
    )


def test_service_boundary_endpoint_validation_is_blocked_without_base_url() -> None:
    module = _load_module()
    config = json.loads(TEMPLATE.read_text(encoding="utf-8"))

    exit_code, summary = module.evaluate_configuration(config)

    assert exit_code == 2
    assert summary["status"] == "blocked_pending_real_https_endpoint"
    assert summary["checks"][0]["status"] == "blocked"
    assert summary["handoff"]["requiredInputs"][0]["logicalName"] == "mchs_api_base_url"
    assert summary["handoff"]["requiredChecks"][0]["path"] == "/healthz"
    assert (
        summary["handoff"]["requiredChecks"][1]["expectedContentType"]
        == "application/json"
    )


def test_service_boundary_endpoint_normalization_rejects_non_https() -> None:
    module = _load_module()

    with pytest.raises(ValueError):
        module.normalize_https_base_url("http://example.org")


def test_service_boundary_endpoint_normalization_rejects_path_segments() -> None:
    module = _load_module()

    with pytest.raises(ValueError):
        module.normalize_https_base_url("https://example.org/api")


def test_service_boundary_endpoint_normalization_strips_trailing_slash() -> None:
    module = _load_module()

    assert (
        module.normalize_https_base_url("https://example.org/") == "https://example.org"
    )


def test_service_boundary_endpoint_preflight_blocks_example_payloads() -> None:
    module = _load_precheck_module()
    operator_input = json.loads(OPERATOR_INPUT.read_text(encoding="utf-8"))
    probe_result = json.loads(PROBE_RESULT.read_text(encoding="utf-8"))

    exit_code, summary = module.evaluate_package(operator_input, probe_result)

    assert exit_code == 2
    assert summary["status"] == "blocked_placeholder_detected"
    assert summary["operatorInput"]["httpsBaseUrlProvided"] is True
    assert summary["operatorInput"]["httpsBaseUrlValid"] is False
    assert summary["operatorInput"]["valueStatus"] == "blocked"
    assert summary["probe"]["placeholderDetected"] is True
    assert summary["probe"]["selectedChecks"]["healthz"]["placeholderDetected"] is True
    assert "Example only" not in json.dumps(summary)


def test_service_boundary_endpoint_preflight_accepts_non_placeholder_probe_json() -> (
    None
):
    module = _load_precheck_module()
    operator_input = {
        "baseUrlEnvironmentVariable": "mchs_api_base_url",
        "healthzPath": "/healthz",
        "httpsBaseUrl": "https://api.mchs.example.com",
        "logicalConnectionReference": "mchs_service_boundary",
        "serverCardPath": "/.well-known/mcp/server-card.json",
        "apiKeySecretConfigured": True,
    }
    probe_result = {
        "status": "probe_passed",
        "checks": [
            {"name": "healthz", "status": "passed", "statusCode": 200},
            {
                "name": "server-card",
                "status": "passed",
                "statusCode": 200,
                "contentType": "application/json",
            },
        ],
    }

    exit_code, summary = module.evaluate_package(operator_input, probe_result)

    assert exit_code == 0
    assert summary["status"] == "operator_package_ready"
    assert summary["operatorInput"]["httpsBaseUrlValid"] is True
    assert summary["operatorInput"]["apiKeySecretConfigured"] is True
    assert summary["probe"]["sourceStatus"] == "probe_passed"
    assert summary["probe"]["requiredChecksPassed"] is True
    assert summary["probe"]["selectedChecks"]["healthz"]["statusCode"] == 200
    assert summary["probe"]["selectedChecks"]["serverCard"]["contentType"] == (
        "application/json"
    )
    assert operator_input["httpsBaseUrl"] not in json.dumps(summary)


def _passed_probe() -> dict:
    return {
        "status": "probe_passed",
        "checks": [
            {"name": "healthz", "status": "passed", "statusCode": 200},
            {"name": "server-card", "status": "passed", "statusCode": 200},
        ],
    }


@pytest.mark.parametrize(
    "base_url",
    [
        "https://synthetic-user:SYNTHETIC_ONLY_PASSWORD@api.example.org",
        "https://SYNTHETIC_ONLY_PASSWORD@api.example.org",
        "https://:SYNTHETIC_ONLY_PASSWORD@api.example.org",
        "https://@api.example.org",
    ],
)
def test_preflight_rejects_url_userinfo_without_logging_it(base_url: str) -> None:
    module = _load_precheck_module()
    probe = _passed_probe()
    probe["checks"][0]["authorization"] = "SYNTHETIC_ONLY_TOKEN"

    with pytest.raises(ValueError, match="must not include user information"):
        module.normalize_https_base_url(base_url)
    exit_code, summary = module.evaluate_package(
        {"httpsBaseUrl": base_url, "apiKeySecretConfigured": True}, probe
    )

    assert exit_code == 2
    assert summary["status"] == "blocked_operator_input_invalid"
    assert summary["operatorInput"]["httpsBaseUrlValid"] is False
    assert summary["probe"]["requiredChecksPassed"] is True
    rendered = json.dumps(summary)
    assert base_url not in rendered
    assert "SYNTHETIC_ONLY" not in rendered


def test_preflight_emits_only_bounded_probe_and_operator_diagnostics() -> None:
    module = _load_precheck_module()
    marker = "SYNTHETIC_ONLY_TOKEN"
    operator_input = {
        "serviceBoundary": {
            "httpsBaseUrl": "https://api.example.org",
            "apiKeySecretConfigured": True,
            "logicalConnectionReference": marker,
            "baseUrlEnvironmentVariable": marker,
            "healthzPath": marker,
            "serverCardPath": marker,
        },
        "authorization": marker,
    }
    probe = _passed_probe()
    probe["status"] = marker
    probe["checks"][0].update(
        {"authorization": marker, "error": marker, "reason": marker, "url": marker}
    )
    probe["checks"][1]["contentType"] = marker
    probe["checks"].extend(
        {"name": marker, "status": marker, "statusCode": marker} for _ in range(100)
    )

    exit_code, summary = module.evaluate_package(operator_input, probe)

    assert exit_code == 0
    assert marker not in json.dumps(summary)
    assert "https://api.example.org" not in json.dumps(summary)
    assert summary["probe"]["sourceStatus"] == "unrecognized"
    assert len(summary["probe"]["checks"]) == 2
    assert summary["probe"]["selectedChecks"]["healthz"] == {
        "name": "healthz",
        "status": "passed",
        "statusCode": 200,
        "placeholderDetected": False,
    }


@pytest.mark.parametrize("status_code", [True, "200", "SYNTHETIC_ONLY_TOKEN", 99, 600])
def test_preflight_omits_non_http_status_codes(status_code: object) -> None:
    module = _load_precheck_module()
    probe = _passed_probe()
    probe["checks"][0]["statusCode"] = status_code

    summary = module.summarize_probe(probe)

    assert "statusCode" not in summary["selectedChecks"]["healthz"]
    assert "SYNTHETIC_ONLY" not in json.dumps(summary)


@pytest.mark.parametrize(
    "base_url",
    [
        "https://[SYNTHETIC_ONLY_TOKEN",
        "https://SYNTHETIC_ONLY_TOKEN\uff1a@api.example.org",
        {"authorization": "SYNTHETIC_ONLY_TOKEN"},
    ],
)
def test_preflight_never_echoes_invalid_url_or_parser_errors(base_url: object) -> None:
    module = _load_precheck_module()

    exit_code, summary = module.evaluate_package(
        {"httpsBaseUrl": base_url, "apiKeySecretConfigured": True}, _passed_probe()
    )

    assert exit_code == 2
    assert summary["operatorInput"]["httpsBaseUrlValid"] is False
    assert "SYNTHETIC_ONLY" not in json.dumps(summary)


def test_preflight_blocks_unknown_probe_status_without_echoing_it() -> None:
    module = _load_precheck_module()
    probe = _passed_probe()
    probe["checks"][0]["status"] = "SYNTHETIC_ONLY_TOKEN"
    probe["checks"][0]["error"] = "SYNTHETIC_ONLY_PASSWORD"

    exit_code, summary = module.evaluate_package(
        {"httpsBaseUrl": "https://api.example.org", "apiKeySecretConfigured": True},
        probe,
    )

    assert exit_code == 2
    assert summary["status"] == "blocked_probe_not_ready"
    assert summary["probe"]["selectedChecks"]["healthz"]["status"] == "unrecognized"
    assert "SYNTHETIC_ONLY" not in json.dumps(summary)


@pytest.mark.parametrize("operator_json", [None, "{SYNTHETIC_ONLY_TOKEN", "[]"])
def test_preflight_cli_hides_file_and_json_errors(
    operator_json: str | None, tmp_path: Path, monkeypatch, capsys
) -> None:
    module = _load_precheck_module()
    operator_path = tmp_path / "SYNTHETIC_ONLY_PASSWORD.json"
    probe_path = tmp_path / "probe.json"
    if operator_json is not None:
        operator_path.write_text(operator_json, encoding="utf-8")
    probe_path.write_text(json.dumps(_passed_probe()), encoding="utf-8")
    monkeypatch.setattr(
        "sys.argv",
        [
            str(PRECHECK),
            "--operator-input",
            str(operator_path),
            "--probe-result",
            str(probe_path),
        ],
    )

    assert module.main() == 2
    captured = capsys.readouterr()

    assert json.loads(captured.out)["status"] == "blocked_package_invalid"
    assert "SYNTHETIC_ONLY" not in captured.out
    assert captured.err == ""


@pytest.mark.parametrize(
    "configuration_value",
    [
        False,
        None,
        1,
        "true",
        "SYNTHETIC_ONLY_TOKEN",
        {"secret": "SYNTHETIC_ONLY_TOKEN"},
    ],
)
def test_preflight_configuration_flag_never_copies_supplied_values(configuration_value):
    module = _load_precheck_module()
    exit_code, summary = module.evaluate_package(
        {
            "httpsBaseUrl": "https://api.example.org",
            "apiKeySecretConfigured": configuration_value,
        },
        _passed_probe(),
    )

    assert exit_code == 2
    assert summary["status"] == "blocked_operator_input_invalid"
    assert summary["operatorInput"]["apiKeySecretConfigured"] is False
    assert "SYNTHETIC_ONLY" not in json.dumps(summary)
