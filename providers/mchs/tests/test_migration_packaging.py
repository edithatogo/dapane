"""Checks also executed against a wheel outside the provider checkout."""

import json
from pathlib import Path

from click.testing import CliRunner

import nwau_py
from nwau_py.cli.main import cli
from nwau_py.scoring import scorer


def test_scorer_implementation_lives_inside_package():
    assert (
        Path(scorer.__file__)
        .resolve()
        .is_relative_to(Path(nwau_py.__file__).resolve().parent)
    )
    assert scorer.score_readmission.__module__ == "nwau_py.scoring.scorer"
    assert callable(scorer._load_resources)


def test_interop_contract_is_available_without_repository_cwd(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    result = CliRunner().invoke(cli, ["interop", "contract"])

    assert result.exit_code == 0, result.output
    contract = json.loads(result.output)
    assert contract["schema_version"] == "1.0"
