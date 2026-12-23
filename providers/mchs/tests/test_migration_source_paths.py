"""Source-pack location checks independent of an official archive checkout."""

from pathlib import Path

import pytest

from nwau_py.data.paths import data_dir, formula_json, sas_table, weights_csv
from nwau_py.source_paths import source_root
from nwau_py.utils import sas_ref_dir


def test_external_pack_is_used_from_an_unrelated_working_directory(
    tmp_path, monkeypatch
):
    pack = tmp_path / "authorised-pack"
    calculators = pack / "archive/sas/NEP25_SAS_NWAU_calculator/calculators"
    calculators.mkdir(parents=True)
    elsewhere = tmp_path / "consumer"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    monkeypatch.setenv("NWAU_SOURCE_ROOT", str(pack))

    assert sas_ref_dir("2025") == calculators
    assert sas_table("nep{suffix}_weights.sas7bdat") == (
        calculators / "nep25_weights.sas7bdat"
    )
    assert data_dir("2025") == pack / "excel_calculator/data"
    assert weights_csv("2025") == pack / "excel_calculator/data/weights.csv"
    assert formula_json("2026") == pack / "excel_calculator/data/2026/formula.json"


@pytest.mark.parametrize("setting", ["", "  ", "missing-pack", "regular-file"])
def test_invalid_explicit_source_root_never_falls_back(tmp_path, monkeypatch, setting):
    (tmp_path / "archive/sas/NEP25_SAS_NWAU_calculator/calculators").mkdir(parents=True)
    (tmp_path / "regular-file").write_text("not a source directory", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("NWAU_SOURCE_ROOT", setting)

    for locate in (sas_ref_dir, data_dir, weights_csv, formula_json):
        with pytest.raises((ValueError, FileNotFoundError), match="NWAU_SOURCE_ROOT"):
            locate("2025")


def test_missing_edition_in_explicit_pack_does_not_use_working_directory(
    tmp_path, monkeypatch
):
    pack = tmp_path / "empty-pack"
    pack.mkdir()
    (tmp_path / "archive/sas/NEP25_SAS_NWAU_calculator/calculators").mkdir(parents=True)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("NWAU_SOURCE_ROOT", str(pack))

    with pytest.raises(FileNotFoundError, match="No SAS reference directory"):
        sas_ref_dir("2025")


def test_unset_override_preserves_existing_relative_paths(tmp_path, monkeypatch):
    (tmp_path / "archive/sas/NEP25_SAS_NWAU_calculator/calculators").mkdir(parents=True)
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("NWAU_SOURCE_ROOT", raising=False)

    assert source_root() == Path(".")
    assert sas_ref_dir() == Path("archive/sas/NEP25_SAS_NWAU_calculator/calculators")
    assert weights_csv() == Path("excel_calculator/data/weights.csv")


def test_explicit_table_directory_remains_authoritative(tmp_path, monkeypatch):
    monkeypatch.setenv("NWAU_SOURCE_ROOT", "")
    assert sas_table("weights.sas7bdat", base_dir=tmp_path) == (
        tmp_path / "weights.sas7bdat"
    )
