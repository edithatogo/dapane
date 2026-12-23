"""Python transport tests for Rust-backed discount and interval entry points."""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction

import pytest

import dapane


def test_evaluate_discount_pbac_and_qld_paf_exact() -> None:
    pbac = dapane.evaluate_discount(
        {
            "schema_version": "0.1",
            "basis": "real",
            "real_rate": Decimal("0.05"),
            "timing": "start_of_year",
            "scale": 2,
            "annual_amounts": ["100", Decimal("105"), Fraction(441, 4)],
        }
    )
    assert pbac["method_version"] == "dapane-discount-v0.1.0"
    assert pbac["horizon_years"] == 3
    assert pbac["present_value_exact"] == {"numerator": "300", "denominator": "1"}
    assert pbac["present_value_rounded"] == "300.00"

    qld = dapane.evaluate_discount(
        {
            "schema_version": "0.1",
            "basis": "real",
            "real_rate": "0.07",
            "timing": "end_of_year",
            "annual_amounts": ["107", "114.49"],
        }
    )
    assert qld["present_value_exact"] == {"numerator": "200", "denominator": "1"}
    assert qld["present_value_rounded"] == "200.00"


def test_evaluate_discount_rejects_float_and_nominal_basis() -> None:
    with pytest.raises(dapane.DapaneError) as exc_info:
        dapane.evaluate_discount(
            {
                "schema_version": "0.1",
                "basis": "real",
                "real_rate": 0.05,
                "timing": "start_of_year",
                "annual_amounts": ["100"],
            }
        )
    assert exc_info.value.code == "invalid_transport"

    with pytest.raises(dapane.DapaneError) as exc_info:
        dapane.evaluate_discount(
            {
                "schema_version": "0.1",
                "basis": "nominal",
                "real_rate": "0.05",
                "timing": "start_of_year",
                "annual_amounts": ["100"],
            }
        )
    assert exc_info.value.code == "basis_mismatch"


def test_evaluate_intervals_json_rejects_non_string_and_invalid_json() -> None:
    with pytest.raises(dapane.DapaneError) as exc_info:
        dapane.evaluate_intervals_json(123)  # type: ignore[arg-type]
    assert exc_info.value.code == "invalid_transport"

    with pytest.raises(dapane.DapaneError) as exc_info:
        dapane.evaluate_intervals_json("{}")
    assert exc_info.value.code in {"invalid_request", "unsupported_schema"}
