import pathlib
import sys

import pytest

from nwau_py import compat as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from nwau_py.utils import impute_adjustment, ra_suffix, sas_ref_dir


def test_ra_suffix():
    assert ra_suffix("2025") == "ra2021"
    assert ra_suffix("2024") == "ra2021"
    assert ra_suffix("2023") == "ra2016"
    assert ra_suffix("2019") == "ra2011"
    assert ra_suffix("2013") == "ra2006"


def test_sas_ref_dir_discovers_calculator_subdirectory_and_fails_closed(
    tmp_path, monkeypatch
):
    monkeypatch.delenv("NWAU_SOURCE_ROOT", raising=False)
    monkeypatch.chdir(tmp_path)
    calculator = (
        tmp_path / "archive" / "sas" / "NEP25_SAS_NWAU_calculator" / "01 Calculators"
    )
    calculator.mkdir(parents=True)

    assert sas_ref_dir("2025") == pathlib.Path(
        "archive/sas/NEP25_SAS_NWAU_calculator/01 Calculators"
    )

    with pytest.raises(FileNotFoundError, match="No SAS reference directory"):
        sas_ref_dir("2026")

    fallback = tmp_path / "archive" / "sas" / "NWAU26_SAS_Calculator"
    fallback.mkdir(parents=True)
    assert sas_ref_dir("2026") == pathlib.Path("archive/sas/NWAU26_SAS_Calculator")


@pytest.mark.parametrize(
    "year",
    [
        "25",
        "junk25",
        "../",
        "/..",
        "2025/",
        "2025\\",
        "2025\x00",
        "\uff12\uff10\uff12\uff15",
    ],
)
def test_sas_ref_dir_rejects_malformed_year_before_source_lookup(monkeypatch, year):
    # An invalid explicit root would fail differently if lookup happened first.
    monkeypatch.setenv("NWAU_SOURCE_ROOT", "")
    with pytest.raises(ValueError, match="four ASCII digits"):
        sas_ref_dir(year)


@pytest.mark.parametrize("escape", ["archive-root", "edition", "calculator"])
def test_sas_ref_dir_rejects_source_pack_symlink_escapes(tmp_path, monkeypatch, escape):
    root = tmp_path / "source-pack"
    root.mkdir()
    outside = tmp_path / "outside-pack"
    outside.mkdir()
    monkeypatch.setenv("NWAU_SOURCE_ROOT", str(root))
    base = root / "archive" / "sas"
    edition = base / "NEP25_SAS_NWAU_calculator"
    if escape == "archive-root":
        base.parent.mkdir()
        base.symlink_to(outside, target_is_directory=True)
    elif escape == "edition":
        base.mkdir(parents=True)
        edition.symlink_to(outside, target_is_directory=True)
    else:
        edition.mkdir(parents=True)
        (edition / "calculators").symlink_to(outside, target_is_directory=True)
    with pytest.raises(ValueError, match="escapes"):
        sas_ref_dir("2025")


def test_impute_adjustment_weighted_average_and_empty_inputs():
    table = pd.DataFrame({"key": [1, 2], "value": [0.25, 0.5]})

    assert impute_adjustment(table, "key", "value", {1: 0.8, 2: 0.2}) == pytest.approx(
        0.3
    )
    assert impute_adjustment(table, "key", "value", {3: 1.0}) == 0.0
    assert impute_adjustment(pd.DataFrame(), "key", "value", {1: 1.0}) == 0.0
    assert impute_adjustment(None, "key", "value", {1: 1.0}) == 0.0
