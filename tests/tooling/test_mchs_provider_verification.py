"""Regression checks for false qualification and excluded source archives."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

MODULE = Path(__file__).resolve().parents[2] / "scripts/verify_mchs_provider.py"
SPEC = importlib.util.spec_from_file_location("verify_mchs_provider", MODULE)
assert SPEC is not None and SPEC.loader is not None
verifier = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verifier)


class QualificationGuardTests(unittest.TestCase):
    def test_empty_or_incomplete_suite_cannot_pass(self):
        result = unittest.TestResult()
        for count in (0, verifier.EXPECTED_TESTS - 1, verifier.EXPECTED_TESTS + 1):
            with self.subTest(count=count):
                result.testsRun = count
                self.assertFalse(verifier.fully_passed(result))
        result.testsRun = verifier.EXPECTED_TESTS
        self.assertTrue(verifier.fully_passed(result))

    def test_skipped_acceptance_case_cannot_pass(self):
        result = unittest.TestResult()
        result.testsRun = verifier.EXPECTED_TESTS
        result.addSkip(unittest.FunctionTestCase(lambda: None), "source unavailable")
        self.assertFalse(verifier.fully_passed(result))

    def test_nested_source_archives_are_rejected_before_loading_distribution(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            wheel = root / "synthetic.whl"
            for name in (
                "archive/sas/synthetic.sas7bdat",
                "excel_calculator/archive/synthetic.xlsx",
                "nwau_py/archive/synthetic.csv",
            ):
                with self.subTest(name=name), zipfile.ZipFile(wheel, "w") as archive:
                    archive.writestr(name, b"explicitly synthetic placeholder")
                with self.assertRaisesRegex(ValueError, "source archive"):
                    verifier.installed_wheel_identity(wheel, root)

    def test_runtime_dependency_drift_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            lock = Path(temporary) / "requirements.txt"
            lock.write_text("numpy==2.5.5\n", encoding="utf-8")
            with patch.object(verifier.importlib.metadata, "version", return_value="2.4.6"):
                with self.assertRaisesRegex(ValueError, "Runtime dependency differs"):
                    verifier.installed_runtime_identity(lock)


if __name__ == "__main__":
    unittest.main()
