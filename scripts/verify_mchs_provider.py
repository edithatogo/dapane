#!/usr/bin/env python3
"""Qualify the installed MCHS provider with independent synthetic cases.

Run with the consumer interpreter and ``-I``. The verifier changes to an empty
temporary directory, verifies installed bytes against the supplied wheel, and
never loads the donor checkout, source archives, reference tables or models.
This is bounded Python/package qualification, not a source-rights decision,
clinical validation, Rust promotion or a complete MCHS-to-Dapane handover.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib
import importlib.metadata
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from decimal import Decimal
from email.parser import BytesParser
from pathlib import Path

EXPECTED_TESTS = 10


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def installed_wheel_identity(wheel: Path, source_root: Path) -> dict:
    """Match the installed distribution and every package byte to this wheel."""
    prefix = Path(sys.prefix).resolve()
    checked = 0
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
        require(
            not any("archive" in name.casefold().split("/") for name in names),
            "A source archive must not be embedded in the wheel",
        )
        distribution = importlib.metadata.distribution("nwau_py")
        metadata_files = [name for name in names if name.endswith(".dist-info/METADATA")]
        require(len(metadata_files) == 1, "Expected exactly one wheel metadata file")
        metadata = BytesParser().parsebytes(archive.read(metadata_files[0]))
        require(metadata["Name"].replace("-", "_") == "nwau_py", "Wrong wheel distribution")
        require(metadata["Version"] == distribution.version, "Installed and wheel versions differ")
        for name in names:
            if not name.startswith(("nwau_py/", "excel_calculator/")) or name.endswith("/"):
                continue
            installed = Path(distribution.locate_file(name)).resolve()
            require(installed.is_relative_to(prefix), f"Package file is outside consumer: {name}")
            require(not installed.is_relative_to(source_root), f"Source checkout imported: {name}")
            require(installed.is_file(), f"Installed package file missing: {name}")
            require(installed.read_bytes() == archive.read(name), f"Installed bytes differ: {name}")
            checked += 1
        require(checked > 0, "Wheel contains no provider package files")
    origins = {}
    for name in ("nwau_py", "excel_calculator", "nwau_py.scoring.scorer"):
        module = importlib.import_module(name)
        # excel_calculator is a legitimate namespace package. Every search path
        # must belong to the installed distribution, including in that case.
        locations = list(getattr(module, "__path__", ()))
        if module.__file__ is not None:
            locations.append(module.__file__)
        require(bool(locations), f"{name} has no verifiable installed origin")
        origins[name] = []
        for location in locations:
            origin = Path(location).resolve()
            require(origin.is_relative_to(prefix), f"{name} is not installed inside the consumer")
            require(
                not origin.is_relative_to(source_root), f"{name} loaded from the source checkout"
            )
            origins[name].append(str(origin))
    return {
        "name": distribution.metadata["Name"],
        "version": distribution.version,
        "wheel": wheel.name,
        "wheel_sha256": hashlib.sha256(wheel.read_bytes()).hexdigest(),
        "verified_package_files": checked,
        "module_origins": origins,
    }


def installed_runtime_identity(lock: Path) -> dict:
    """Check every runtime pin before claiming the locked installation passed."""
    text = lock.read_text(encoding="utf-8")
    pins = re.findall(r"^([a-z][a-z0-9-]*)==([^\\\s]+)", text, re.MULTILINE)
    require(bool(pins), "Runtime lock contains no pinned packages")
    require(len(dict(pins)) == len(pins), "Runtime lock contains duplicate packages")
    for name, expected in pins:
        actual = importlib.metadata.version(name)
        require(actual == expected, f"Runtime dependency differs: {name} {actual} != {expected}")
    return {
        "lock": lock.name,
        "lock_sha256": hashlib.sha256(lock.read_bytes()).hexdigest(),
        "packages": dict(pins),
    }


def fully_passed(result: unittest.TestResult) -> bool:
    """Incomplete, skipped or empty acceptance suites cannot qualify a package."""
    return result.testsRun == EXPECTED_TESTS and result.wasSuccessful() and not result.skipped


class InstalledProviderTests(unittest.TestCase):
    """Exercise public installed boundaries with invented inputs only."""

    @staticmethod
    def terms() -> dict[str, Decimal]:
        # Independent hand calculation: 6.6 + 1 - .3 - .4 - .2 - .3 = 6.4.
        # The explicitly invented price is 17 AUD/NWAU, giving 108.8 AUD.
        return {
            key: Decimal(value)
            for key, value in {
                "PW": "2",
                "APaed": "1.1",
                "AInd": ".1",
                "ARes": ".2",
                "ART": ".3",
                "ADia": ".4",
                "ATreat": ".5",
                "AICU": ".1",
                "ICU_hours": "10",
                "APPS": ".1",
                "LOS": "2",
                "AAcc": ".2",
                "AHAC": ".1",
                "PWAHR": "3",
                "AAHR": ".1",
                "NEP": "17",
            }.items()
        }

    def test_decimal_equation_has_independent_activity_and_currency_results(self) -> None:
        from nwau_py.calculators.nep26_equation import evaluate

        result = evaluate(self.terms())
        self.assertEqual(result.activity_nwau, Decimal("6.4"))
        self.assertEqual(result.amount_aud, Decimal("108.8"))
        self.assertEqual(result.formula_version, "NEP26-section-2.3-pre-floor-v1")

    def test_equation_rejects_missing_extra_float_and_nonfinite_terms(self) -> None:
        from nwau_py.calculators.nep26_equation import evaluate

        for case in ("missing", "extra", "float", "nonfinite"):
            with self.subTest(case=case):
                terms = self.terms()
                if case == "missing":
                    del terms["NEP"]
                elif case == "extra":
                    terms["AC19"] = Decimal("0")
                elif case == "float":
                    terms["PW"] = 2.0
                else:
                    terms["PW"] = Decimal("NaN")
                with self.assertRaises(ValueError):
                    evaluate(terms)

    def test_equation_preserves_negative_prefloor_activity(self) -> None:
        from nwau_py.calculators.nep26_equation import evaluate

        terms = self.terms()
        terms["APPS"] = Decimal("10")
        self.assertEqual(evaluate(terms).activity_nwau, Decimal("-23.3"))

    def test_explicit_formula_evaluation_and_unsupported_operator(self) -> None:
        import polars as pl
        from nwau_py.calculators.funding_formula import calculate_funding

        frame = pl.DataFrame({"A": [3, 5]})
        formula = {"variables": {"X": "A"}, "steps": ["NWAU = X * 2"]}
        self.assertEqual(calculate_funding(frame, formula).to_list(), [6, 10])
        formula["steps"] = ["NWAU = X ^ 2"]
        with self.assertRaises(ValueError):
            calculate_funding(frame, formula)

    def test_classification_editions_are_retained_and_mismatches_rejected(self) -> None:
        from nwau_py.classification_validation import (
            ClassificationValidationError,
            validate_aecc_input,
            validate_ar_drg_input,
        )

        accepted = validate_ar_drg_input(("DRG",), year="2026", version="v12.0")
        self.assertTrue(accepted.is_valid)
        self.assertEqual(accepted.pricing_year, "2026")
        self.assertEqual(accepted.declared_version, "v12.0")
        for call in (
            lambda: validate_ar_drg_input(("LOS",), year="2026", version="v12.0"),
            lambda: validate_ar_drg_input(("DRG",), year="2026", version="v11.0"),
            lambda: validate_aecc_input(("AECC",), year="2026", version="UDG_v1.3"),
        ):
            with self.assertRaises(ClassificationValidationError):
                call()

    def test_unavailable_pricing_year_and_source_tables_fail_closed(self) -> None:
        from nwau_py.price_registry import PriceRegistryError, get_national_price
        from nwau_py.utils import sas_ref_dir

        with self.assertRaises(PriceRegistryError):
            get_national_price("1999")
        with self.assertRaises(FileNotFoundError):
            sas_ref_dir("2025")

    def test_public_scorer_is_installed_without_source_layout(self) -> None:
        from nwau_py import score_readmission
        from nwau_py.scoring.scorer import score_readmission as implementation

        self.assertIs(score_readmission, implementation)

    @staticmethod
    def run_entrypoint(name: str, *arguments: str, stdin: str | None = None) -> str:
        entry = Path(sys.executable).parent / name
        require(entry.is_file(), f"Missing installed entrypoint: {name}")
        completed = subprocess.run(
            [sys.executable, "-I", str(entry), *arguments],
            input=stdin,
            text=True,
            capture_output=True,
            check=True,
            timeout=30,
        )
        return completed.stdout

    def test_installed_cli_help_and_interop_contract(self) -> None:
        self.assertIn("acute", self.run_entrypoint("funding-calculator", "--help"))
        contract = json.loads(self.run_entrypoint("funding-calculator", "interop", "contract"))
        self.assertEqual(contract["tool"]["name"], "funding-calculator")

    def test_installed_mcp_schema_and_unsupported_year(self) -> None:
        from nwau_py import mcp_server

        schema = json.loads(
            mcp_server.read_resource("mchs://schemas/calculator")["contents"][0]["text"]
        )
        self.assertEqual(schema["title"], "Calculator")
        response = mcp_server.call_tool(
            "mchs.validate_input",
            {
                "calculatorId": "acute",
                "year": "2030",
                "inputs": {},
            },
        )["structuredContent"]
        self.assertFalse(response["valid"])
        self.assertEqual(response["diagnostics"]["diagnostics"][0]["code"], "MCHS-ERR-SCOPE-001")

    def test_installed_stdio_protocol_and_existing_server_identity(self) -> None:
        message = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}
        response = json.loads(self.run_entrypoint("mchs-mcp", stdin=json.dumps(message) + "\n"))
        self.assertEqual(response["id"], 1)
        self.assertEqual(response["result"]["serverInfo"]["name"], "mchs")
        self.assertEqual(
            response["result"]["serverInfo"]["version"], importlib.metadata.version("nwau_py")
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wheel", required=True, type=Path)
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--runtime-lock", required=True, type=Path)
    parser.add_argument("--source-commit", default=None)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    wheel, source_root, output = (
        args.wheel.resolve(),
        args.source_root.resolve(),
        args.output.resolve(),
    )
    require(sys.flags.isolated == 1, "Run this verifier with python -I")
    require(platform.python_version() == "3.15.2", "Expected CPython 3.15.2")
    require(platform.python_implementation() == "CPython", "Expected CPython")
    require(
        args.source_commit is None or re.fullmatch(r"[0-9a-f]{40}", args.source_commit),
        "Invalid source commit",
    )
    receipt = {
        "schema_version": 1,
        "scope": "installed-mchs-python-synthetic-compatibility",
        "source_commit": args.source_commit,
        "expected_tests": EXPECTED_TESTS,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "status": "failed",
        "source_archives_supplied": False,
        "official_calculator_parity_qualified": False,
        "rust_default_promotion_qualified": False,
        "repository_retirement_qualified": False,
    }
    original_cwd = Path.cwd()
    source_environment = os.environ.pop("NWAU_SOURCE_ROOT", None)
    runtime_lock = args.runtime_lock.resolve()
    try:
        with tempfile.TemporaryDirectory(prefix="dapane-mchs-installed-") as directory:
            os.chdir(directory)
            receipt["distribution"] = installed_wheel_identity(wheel, source_root)
            receipt["runtime"] = installed_runtime_identity(runtime_lock)
            suite = unittest.defaultTestLoader.loadTestsFromTestCase(InstalledProviderTests)
            require(suite.countTestCases() == EXPECTED_TESTS, "Unexpected acceptance test count")
            result = unittest.TextTestRunner(verbosity=2).run(suite)
            receipt.update(
                tests_run=result.testsRun,
                failures=len(result.failures),
                errors=len(result.errors),
                skipped=len(result.skipped),
                status="passed" if fully_passed(result) else "failed",
            )
    except Exception as error:
        receipt["error"] = f"{type(error).__name__}: {error}"
    finally:
        os.chdir(original_cwd)
        if source_environment is not None:
            os.environ["NWAU_SOURCE_ROOT"] = source_environment
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2, sort_keys=True))
    return 0 if receipt["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
