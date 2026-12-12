"""Receiving-path and evidence guards; these do not qualify hosted Julia runs."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROVIDER = "providers/mchs"
CANDIDATE = f"{PROVIDER}/julia-binding"
PREFLIGHT = ROOT / PROVIDER / "scripts/rehearse_julia_registry_history.sh"
WORKFLOWS = {
    "native": "mchs-julia-qualification.yml",
    "registry": "mchs-julia-registry-history.yml",
    "synthetic": "mchs-julia-synthetic-transfer.yml",
}
NATIVE_RECEIPTS = {
    f"{PROVIDER}/qualification-evidence/{name}"
    for name in (
        "source-revision.txt",
        "requested-toolchains.txt",
        "rustc.txt",
        "cargo.txt",
        "julia.txt",
        "native-build.log",
        "native-staging.json",
        "candidate.toml",
        "candidate.log",
    )
}
REGISTRY_RECEIPTS = {"registry-history-evidence/history.txt"} | {
    f"registry-history-evidence/{route}.{suffix}"
    for route in (
        "original",
        "relocated_old",
        "relocated_candidate",
        "restored_original",
    )
    for suffix in ("toml", "log")
}


def mapping_block(text: str, key: str, indent: int) -> str:
    """Read one indented mapping in the receiving workflows' fixed YAML style."""
    lines = text.splitlines()
    marker = re.compile(rf"^{' ' * indent}{re.escape(key)}:\s*(?:#.*)?$")
    matches = [index for index, line in enumerate(lines) if marker.fullmatch(line)]
    if len(matches) != 1:
        raise AssertionError(f"Expected one {key!r} mapping at indentation {indent}")
    start = matches[0] + 1
    end = start
    while end < len(lines):
        line = lines[end]
        if line.strip() and not line.lstrip().startswith("#"):
            if len(line) - len(line.lstrip()) <= indent:
                break
        end += 1
    return "\n".join(lines[start:end])


def steps(text: str) -> list[str]:
    """Extract explicit steps, without interpreting YAML aliases or templates."""
    return [
        match.group()
        for match in re.finditer(r"(?ms)^      - (?:uses|name):.*?(?=^      - |\Z)", text)
    ]


def upload_paths(step: str) -> list[str]:
    lines = step.splitlines()
    matches = [
        (index, re.fullmatch(r"          path:\s*(.*)", line))
        for index, line in enumerate(lines)
        if re.fullmatch(r"          path:\s*(.*)", line)
    ]
    if len(matches) != 1:
        raise AssertionError("An artifact upload must have one explicit path field")
    index, match = matches[0]
    assert match is not None
    value = match.group(1).strip()
    if value != "|":
        return [value.strip("\"'")]
    result = []
    for line in lines[index + 1 :]:
        if line.strip() and len(line) - len(line.lstrip()) <= 10:
            break
        if line.strip() and not line.lstrip().startswith("#"):
            result.append(line.strip().strip("\"'"))
    if not result:
        raise AssertionError("An artifact path allowlist must not be empty")
    return result


def preflight_has_early_exit(source: str) -> bool:
    """Refuse to execute an old script that would ignore --inputs-only."""
    side_effect = re.search(
        r"(?m)^\s*(?:mkdir\b|scratch=\$\(mktemp\b|git\s+clone\b|julia\b)",
        source,
    )
    if side_effect is None:
        return False
    prefix = source[: side_effect.start()]
    return "--inputs-only" in prefix and re.search(r"(?m)^\s*exit 0\s*$", prefix) is not None


class RegistryPreflightTests(unittest.TestCase):
    def setUp(self):
        # This assertion happens before any invocation of the rehearsal script.
        self.assertTrue(
            preflight_has_early_exit(PREFLIGHT.read_text(encoding="utf-8")),
            "Refusing to execute rehearsal without an early --inputs-only exit",
        )
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.unrelated = Path(self.temporary.name)
        guarded_bin = self.unrelated / "bin"
        guarded_bin.mkdir()
        git = shutil.which("git")
        self.assertIsNotNone(git)
        # Even a regressed preflight cannot clone, create an evidence directory,
        # start Julia, or fetch remote material during this source-level test.
        wrapper = (
            f"#!{sys.executable}\n"
            "import os, subprocess, sys\n"
            "name = os.path.basename(sys.argv[0])\n"
            "args = sys.argv[1:]\n"
            "operation = args[2:] if args[:1] == ['-C'] else args\n"
            "if name != 'git' or operation[:1] != ['rev-parse']:\n"
            "    print('preflight side effect rejected: ' + name, file=sys.stderr)\n"
            "    sys.exit(97)\n"
            f"sys.exit(subprocess.run([{git!r}, *args], check=False).returncode)\n"
        )
        for name in ("git", "mkdir", "mktemp", "julia", "curl", "wget"):
            path = guarded_bin / name
            path.write_text(wrapper, encoding="utf-8")
            path.chmod(0o755)
        self.environment = {
            **os.environ,
            "PATH": str(guarded_bin) + os.pathsep + os.environ.get("PATH", ""),
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_ALLOW_PROTOCOL": "",
        }

    def invoke(self, cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["bash", str(PREFLIGHT), *args],
            cwd=cwd,
            env=self.environment,
            text=True,
            capture_output=True,
            timeout=10,
            check=False,
        )

    def expected_identity(self) -> dict[str, str]:
        def revision(expression: str) -> str:
            return subprocess.check_output(
                ["git", "-C", str(ROOT), "rev-parse", expression], text=True
            ).strip()

        return {
            "receiver_revision": revision("HEAD"),
            "receiver_tree": revision("HEAD^{tree}"),
            "candidate_subdir": CANDIDATE,
            "candidate_tree": revision(f"HEAD:{CANDIDATE}"),
        }

    def assert_identity(self, cwd: Path):
        result = self.invoke(cwd, "--inputs-only")
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertEqual(len(lines), 4, result.stdout)
        self.assertTrue(all("=" in line for line in lines), result.stdout)
        values = dict(line.split("=", 1) for line in lines)
        self.assertEqual(values, self.expected_identity())
        self.assertFalse((cwd / "registry-history-evidence").exists())
        self.assertFalse((ROOT / "registry-history-evidence").exists())

    def test_receiving_identity_from_repository_root(self):
        self.assert_identity(ROOT)

    def test_receiving_identity_from_unrelated_working_directory(self):
        self.assert_identity(self.unrelated)

    def test_invalid_arguments_fail_before_side_effects(self):
        for arguments in (
            ("--unknown",),
            ("--inputs-only", "extra"),
            ("--", "--inputs-only"),
        ):
            with self.subTest(arguments=arguments):
                result = self.invoke(self.unrelated, *arguments)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertNotIn("side effect rejected", result.stderr)
                self.assertFalse((self.unrelated / "registry-history-evidence").exists())
                self.assertFalse((ROOT / "registry-history-evidence").exists())


class ReceivingWorkflowTests(unittest.TestCase):
    def workflow(self, kind: str) -> str:
        path = ROOT / ".github/workflows" / WORKFLOWS[kind]
        self.assertTrue(path.is_file(), f"Missing receiving workflow: {path.name}")
        return path.read_text(encoding="utf-8")

    def job(self, text: str, name: str) -> str:
        return mapping_block(mapping_block(text, "jobs", 0), name, 2)

    def uploads(self, text: str) -> list[str]:
        return [step for step in steps(text) if "uses: actions/upload-artifact@" in step]

    def test_external_actions_are_immutable_and_permissions_read_only(self):
        for kind in WORKFLOWS:
            with self.subTest(workflow=kind):
                text = self.workflow(kind)
                self.assertRegex(mapping_block(text, "permissions", 0), r"(?m)^  contents: read$")
                self.assertNotRegex(text, r"(?m)^\s*[a-z-]+:\s*write\s*$")
                actions = re.findall(r"(?m)^\s*(?:- )?uses:\s*(\S+)", text)
                self.assertTrue(actions)
                for action in actions:
                    if not action.startswith("./"):
                        self.assertRegex(action, r"^[^@\s]+@[0-9a-f]{40}$")
                for step in steps(text):
                    if "uses: actions/checkout@" in step:
                        self.assertIn("persist-credentials: false", step)

    def test_native_matrix_preserves_the_three_qualified_platforms(self):
        text = self.workflow("native")
        matrix = re.findall(r"- os: ([a-z-]+)\s+\n?\s*julia: ['\"]([0-9.]+)['\"]", text)
        self.assertCountEqual(
            matrix,
            [("ubuntu-latest", "1.11.9"), ("macos-latest", "1.13.4"), ("windows-latest", "1.13.4")],
        )

    def test_native_build_and_install_use_the_receiving_provider(self):
        text = self.workflow("native")
        environment = mapping_block(self.job(text, "installed-consumer"), "env", 4)
        self.assertRegex(environment, r"(?m)^      RUSTUP_TOOLCHAIN: '1\.100\.1'$")
        triggers = mapping_block(text, "on", 0)
        for event in ("pull_request", "push"):
            paths = mapping_block(mapping_block(triggers, event, 2), "paths", 4)
            self.assertIn("- 'providers/mchs/.cargo/**'", paths)
            self.assertIn("- '.cargo/**'", paths)
        self.assertIn(f"working-directory: {PROVIDER}", text)
        self.assertRegex(text, r"cargo build --locked --manifest-path rust/Cargo\.toml\b")
        self.assertRegex(
            text,
            r"\$script\s*=\s*Join-Path \$env:GITHUB_WORKSPACE "
            r"['\"]providers/mchs/scripts/qualify_julia_consumer\.jl['\"]",
        )
        for path in (
            f"{PROVIDER}/scripts/qualify_julia_consumer.jl",
            f"HEAD:{CANDIDATE}",
            f"{PROVIDER}/rust/target/release/",
        ):
            self.assertIn(path, text)
        invocation = next((line for line in text.splitlines() if "$script candidate " in line), "")
        self.assertIn(CANDIDATE, invocation, "Pass the receiving PackageSpec subdir explicitly")
        self.assertNotRegex(text, r"\$script\s+nwaucore\b")
        script = (ROOT / PROVIDER / "scripts/qualify_julia_consumer.jl").read_text(encoding="utf-8")
        self.assertRegex(script, r"PackageSpec\([^\n]*subdir\s*=\s*candidate_subdir")
        self.assertNotIn('subdir="julia-binding"', script)

    def test_receiving_workflow_changes_run_the_provider_guards(self):
        text = (ROOT / ".github/workflows/mchs-provider.yml").read_text(encoding="utf-8")
        triggers = mapping_block(text, "on", 0)
        required = {"tests/tooling/test_mchs_julia_validation.py"} | {
            f".github/workflows/{name}" for name in WORKFLOWS.values()
        }
        for event in ("pull_request", "push"):
            with self.subTest(event=event):
                paths = mapping_block(mapping_block(triggers, event, 2), "paths", 4)
                actual = {
                    line.strip()[2:].strip("\"'")
                    for line in paths.splitlines()
                    if line.strip().startswith("- ")
                }
                self.assertFalse(required - actual, f"Uncovered guard inputs: {required - actual}")

    def test_native_upload_contains_only_the_explicit_text_receipts(self):
        text = self.workflow("native")
        uploads = self.uploads(text)
        self.assertEqual(len(uploads), 1)
        paths = upload_paths(uploads[0])
        self.assertEqual(len(paths), len(set(paths)), "Duplicate artifact paths")
        self.assertEqual(set(paths), NATIVE_RECEIPTS)
        self.assertNotIn("native-qualification-only.zip", uploads[0])

    def test_registry_rehearsal_uses_receiving_scripts_and_receipt_allowlist(self):
        text = self.workflow("registry")
        self.assertIn(f"bash {PROVIDER}/scripts/rehearse_julia_registry_history.sh", text)
        self.assertIn(f"{PROVIDER}/scripts/rehearse_julia_registry_resolution.jl", text)
        self.assertIn(f"{CANDIDATE}/**", text)
        self.assertNotRegex(text, r"\bgit\s+push\b|\bgh\s+release\b")
        uploads = self.uploads(text)
        self.assertEqual(len(uploads), 1)
        paths = upload_paths(uploads[0])
        self.assertEqual(len(paths), len(set(paths)))
        self.assertEqual(set(paths), REGISTRY_RECEIPTS)

    def test_synthetic_transfer_uses_independent_producer_and_consumer_jobs(self):
        text = self.workflow("synthetic")
        producer = self.job(text, "producer")
        consumer = self.job(text, "consumer")
        self.assertRegex(consumer, r"(?m)^    needs: (?:producer|\[producer\])$")
        for job in (producer, consumer):
            self.assertRegex(job, r"(?m)^    runs-on: ubuntu-latest$")
            self.assertIn(f"HEAD:{CANDIDATE}", job)
            self.assertIn(f"python {PROVIDER}/scripts/rehearse_julia_native_transfer.py", job)
            self.assertNotRegex(job, r"(?m)^\s*(?:cargo\s+(?:build|test)|julia)\b")
        self.assertIn(" produce ", producer)
        self.assertIn(" verify ", consumer)
        self.assertIn("needs.producer.outputs.archive_sha256", consumer)
        self.assertIn(' --digest "$EXPECTED_DIGEST"', consumer)
        self.assertIn("uses: actions/download-artifact@", consumer)
        producer_uploads, consumer_uploads = self.uploads(producer), self.uploads(consumer)
        self.assertEqual(len(producer_uploads), 1)
        self.assertEqual(len(consumer_uploads), 1)
        self.assertEqual(
            upload_paths(producer_uploads[0]), ["${{ runner.temp }}/synthetic-transfer.zip"]
        )
        self.assertEqual(
            upload_paths(consumer_uploads[0]),
            ["${{ runner.temp }}/synthetic-transfer-receipt.json"],
        )


if __name__ == "__main__":
    unittest.main()
