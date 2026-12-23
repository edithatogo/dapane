"""Rejection and private restoration checks for the fixed MCHS cutover tools."""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


RELEASE = load("mchs_release_continuity")
HISTORY = load("mchs_history_recovery")
with patch.dict("sys.modules", {"mchs_release_continuity": RELEASE}):
    GO = load("mchs_go_continuity")


class ReleaseContinuityTests(unittest.TestCase):
    def test_fixed_plan_matches_all_original_assets(self):
        plan = RELEASE.load_plan()
        self.assertEqual(sum(len(item["assets"]) for item in plan["releases"]), 16)
        self.assertEqual(
            sum(asset["bytes"] for item in plan["releases"] for asset in item["assets"]), 879934
        )

    def test_plan_rejects_changed_bytes_duplicate_names_or_arbitrary_urls(self):
        original = RELEASE.load_plan()
        for field, value in (
            ("source_url", "https://example.invalid/asset"),
            ("target_url", "https://github.com/other/repository/releases/download/tag/asset"),
            ("name", "../../escape"),
            ("sha256", "0" * 64),
            ("bytes", 1),
        ):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as directory:
                plan = copy.deepcopy(original)
                plan["releases"][0]["assets"][0][field] = value
                path = Path(directory) / "plan.json"
                path.write_text(json.dumps(plan))
                with patch.object(RELEASE, "PLAN", path), self.assertRaises(ValueError):
                    RELEASE.load_plan()

    def test_tampered_asset_and_existing_output_are_rejected(self):
        asset = {"name": "original.txt", "bytes": 4, "sha256": hashlib.sha256(b"safe").hexdigest()}
        RELEASE.verify_bytes(b"safe", asset)
        with self.assertRaises(ValueError):
            RELEASE.verify_bytes(b"evil", asset)
        with self.assertRaises(ValueError):
            RELEASE.verify_bytes(b"safe-more", asset)

    def test_source_provenance_must_match_pinned_tag_inventory(self):
        original = RELEASE.load_plan()
        for field in ("source_inventory_commit", "source_tag_object", "source_commit"):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as directory:
                plan = copy.deepcopy(original)
                holder = plan if field == "source_inventory_commit" else plan["releases"][0]
                holder[field] = "a" * 40
                path = Path(directory) / "plan.json"
                path.write_text(json.dumps(plan))
                with patch.object(RELEASE, "PLAN", path), self.assertRaises(ValueError):
                    RELEASE.load_plan()

    def test_recovery_rejects_symlinked_release_directory(self):
        plan = RELEASE.load_plan()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            output = root / "output"
            output.mkdir()
            outside = root / "outside"
            outside.mkdir()
            (output / plan["releases"][0]["target_tag"]).symlink_to(
                outside, target_is_directory=True
            )
            with patch.object(RELEASE, "download") as fetch, self.assertRaises(ValueError):
                RELEASE.recover(plan, output)
            fetch.assert_not_called()
            self.assertEqual(list(outside.iterdir()), [])

    def test_release_mutations_cannot_run_from_local_or_pr_context(self):
        for environment in (
            {},
            {
                "GITHUB_REPOSITORY": "edithatogo/dapane",
                "GITHUB_REF": "refs/pull/141/merge",
                "GITHUB_EVENT_NAME": "workflow_dispatch",
                "GITHUB_WORKFLOW": "MCHS historical release continuity",
            },
            {
                "GITHUB_REPOSITORY": "another/dapane",
                "GITHUB_REF": "refs/heads/main",
                "GITHUB_EVENT_NAME": "workflow_dispatch",
                "GITHUB_WORKFLOW": "MCHS historical release continuity",
            },
        ):
            with patch.dict("os.environ", environment, clear=True), self.assertRaises(ValueError):
                RELEASE.workflow_guard()

    def test_every_draft_is_verified_before_first_publication(self):
        plan = RELEASE.load_plan()
        releases = {item["target_tag"]: {"draft": True} for item in plan["releases"]}
        with (
            patch.object(RELEASE, "all_releases", return_value=releases),
            patch.object(RELEASE, "verify_release_metadata"),
            patch.object(
                RELEASE, "verify_uploaded_assets", side_effect=[None, ValueError("mismatch")]
            ),
            patch.object(RELEASE, "gh") as write,
            self.assertRaises(ValueError),
        ):
            RELEASE.publish_verified(plan)
        write.assert_not_called()

    def test_published_releases_are_not_edited(self):
        plan = RELEASE.load_plan()
        releases = {item["target_tag"]: {"draft": False} for item in plan["releases"]}
        with (
            patch.object(RELEASE, "all_releases", return_value=releases),
            patch.object(RELEASE, "verify_release_metadata"),
            patch.object(RELEASE, "verify_uploaded_assets"),
            patch.object(RELEASE, "release_state", return_value=[]),
            patch.object(RELEASE, "gh") as write,
        ):
            RELEASE.publish_verified(plan)
        write.assert_not_called()

    def test_recipe_files_are_untouched_if_public_readback_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            with (
                patch("sys.argv", ["continuity", "activate-recipes", "--output", directory]),
                patch.object(RELEASE, "verify_public", side_effect=ValueError("not public")),
                patch.object(RELEASE, "activate_recipes") as edit,
                self.assertRaises(ValueError),
            ):
                RELEASE.main()
            edit.assert_not_called()

    def test_staging_waits_for_created_draft_and_uploaded_asset_visibility(self):
        release = RELEASE.load_plan()["releases"][0]
        tag = release["target_tag"]
        empty = {"draft": True, "assets": []}
        complete = {"draft": True, "assets": release["assets"]}
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            (output / tag).mkdir()
            with (
                patch.object(RELEASE, "recover"),
                patch.object(
                    RELEASE,
                    "all_releases",
                    side_effect=[{}, {}, {tag: empty}, {tag: empty}, {tag: complete}],
                ),
                patch.object(RELEASE.time, "sleep") as sleep,
                patch.object(RELEASE, "gh", return_value="[]") as command,
                patch.object(RELEASE, "verify_release_metadata") as metadata,
                patch.object(RELEASE, "verify_uploaded_assets") as assets,
                patch.object(RELEASE, "release_state", return_value=[{"tag": tag}]),
            ):
                self.assertEqual(
                    RELEASE.stage_drafts({"releases": [release]}, output, "a" * 40),
                    [{"tag": tag}],
                )
            calls = [call.args for call in command.call_args_list]
            self.assertEqual(sum(args[:2] == ("release", "create") for args in calls), 1)
            self.assertEqual(
                sum(args[:2] == ("release", "upload") for args in calls),
                len(release["assets"]),
            )
            self.assertEqual(sleep.call_count, 2)
            self.assertEqual(metadata.call_count, 2)
            assets.assert_called_once_with(complete, release)

    def test_readback_timeout_is_bounded_and_never_repeats_a_mutation(self):
        with (
            patch.object(RELEASE, "all_releases", return_value={}) as read,
            patch.object(RELEASE.time, "sleep") as sleep,
            patch.object(RELEASE, "gh") as write,
            self.assertRaisesRegex(RuntimeError, "bounded readback window"),
        ):
            RELEASE.readback_release("mchs-legacy-v0.2.2")
        self.assertEqual(read.call_count, 5)
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [1, 2, 4, 8])
        write.assert_not_called()

    def test_readback_rejects_unexpected_or_duplicate_assets_without_retry(self):
        for names in (["expected", "unexpected"], ["expected", "expected"]):
            with (
                self.subTest(names=names),
                patch.object(
                    RELEASE,
                    "all_releases",
                    return_value={
                        "tag": {"assets": [{"name": name} for name in names]},
                    },
                ) as read,
                patch.object(RELEASE.time, "sleep") as sleep,
                self.assertRaises(ValueError),
            ):
                RELEASE.readback_release("tag", asset_names={"expected"})
            read.assert_called_once()
            sleep.assert_not_called()

    def test_public_state_is_not_reported_until_draft_flag_clears(self):
        release = RELEASE.load_plan()["releases"][0]
        tag = release["target_tag"]
        public = {"id": 1, "draft": False, "target_commitish": "a" * 40}
        with (
            patch.object(
                RELEASE,
                "all_releases",
                side_effect=[
                    {tag: {**public, "draft": True}},
                    {tag: public},
                ],
            ),
            patch.object(RELEASE.time, "sleep") as sleep,
            patch.object(RELEASE, "verify_release_metadata") as verify,
        ):
            result = RELEASE.release_state({"releases": [release]}, published=True)
        self.assertFalse(result[0]["draft"])
        sleep.assert_called_once_with(1)
        verify.assert_called_once_with(public, release)


class GoContinuityTests(unittest.TestCase):
    @staticmethod
    def prepared_release(*, draft=False):
        target = "a" * 40
        return {
            "target_commitish": target,
            "body": GO.notes(target),
            "name": GO.TITLE,
            "assets": [],
            "prerelease": True,
            "draft": draft,
        }

    def test_published_go_tag_waits_only_for_anonymous_visibility(self):
        actual = self.prepared_release()
        matching = [{"object": {"type": "commit", "sha": actual["target_commitish"]}}]
        with (
            patch.object(GO.subprocess, "run"),
            patch.object(GO.subprocess, "check_output", return_value=b"same-tree\n"),
            patch.object(GO, "tag_refs", side_effect=[[], [], matching]) as read,
            patch.object(GO.time, "sleep") as sleep,
            patch.object(GO, "gh") as write,
        ):
            self.assertEqual(GO.verify_release(actual), actual["target_commitish"])
        self.assertEqual(read.call_count, 3)
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [1, 2])
        write.assert_not_called()

    def test_published_go_tag_absence_has_a_finite_readonly_window(self):
        with (
            patch.object(GO.subprocess, "run"),
            patch.object(GO.subprocess, "check_output", return_value=b"same-tree\n"),
            patch.object(GO, "tag_refs", return_value=[]) as read,
            patch.object(GO.time, "sleep") as sleep,
            patch.object(GO, "gh") as write,
            self.assertRaisesRegex(ValueError, "missing its expected tag"),
        ):
            GO.verify_release(self.prepared_release())
        self.assertEqual(read.call_count, 5)
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [1, 2, 4, 8])
        write.assert_not_called()

    def test_published_go_tag_rejects_visible_drift_without_another_read(self):
        actual = self.prepared_release()
        correct = {"object": {"type": "commit", "sha": actual["target_commitish"]}}
        for absent_reads in (0, 1):
            for wrong in (
                [{"object": {"type": "commit", "sha": "b" * 40}}],
                [{"object": {"type": "tag", "sha": actual["target_commitish"]}}],
                [correct, correct],
            ):
                with (
                    self.subTest(absent_reads=absent_reads, wrong=wrong),
                    patch.object(GO.subprocess, "run"),
                    patch.object(GO.subprocess, "check_output", return_value=b"same-tree\n"),
                    patch.object(
                        GO, "tag_refs", side_effect=[[]] * absent_reads + [wrong, [correct]]
                    ) as read,
                    patch.object(GO.time, "sleep") as sleep,
                    patch.object(GO, "gh") as write,
                    self.assertRaisesRegex(ValueError, "Existing Go tag differs"),
                ):
                    GO.verify_release(actual)
                self.assertEqual(read.call_count, absent_reads + 1)
                self.assertEqual(
                    [call.args[0] for call in sleep.call_args_list], [1] * absent_reads
                )
                write.assert_not_called()

    def test_draft_go_tag_absence_is_checked_immediately(self):
        actual = self.prepared_release(draft=True)
        with (
            patch.object(GO.subprocess, "run"),
            patch.object(GO.subprocess, "check_output", return_value=b"same-tree\n"),
            patch.object(GO, "tag_refs", return_value=[]) as read,
            patch.object(GO.time, "sleep") as sleep,
        ):
            self.assertEqual(GO.verify_release(actual), actual["target_commitish"])
        read.assert_called_once_with()
        sleep.assert_not_called()

    def test_source_drift_is_rejected_before_any_go_tag_read(self):
        with (
            patch.object(GO.subprocess, "run"),
            patch.object(GO.subprocess, "check_output", side_effect=[b"old-tree", b"new-tree"]),
            patch.object(GO, "tag_refs") as read,
            patch.object(GO.time, "sleep") as sleep,
            self.assertRaisesRegex(ValueError, "Prepared Go source"),
        ):
            GO.verify_release(self.prepared_release())
        read.assert_not_called()
        sleep.assert_not_called()

    def test_go_tag_lookup_selects_only_the_fixed_module_tag(self):
        expected = {"ref": f"refs/tags/{GO.TAG}"}
        with patch.object(
            GO,
            "public_metadata",
            return_value=[expected, {"ref": f"refs/tags/{GO.TAG}-unexpected"}],
        ):
            self.assertEqual(GO.tag_refs(), [expected])

    def test_go_module_retains_original_provider_license(self):
        expected = hashlib.sha256((ROOT / "providers/mchs/LICENSE").read_bytes()).hexdigest()
        self.assertEqual(GO.verify_module_license(ROOT / GO.DIRECTORY), expected)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
            with self.assertRaises(ValueError):
                GO.verify_module_license(path)

    def test_only_fixed_version_or_exact_commit_can_be_qualified(self):
        for revision in ("main", "v0.2.0", "--help", "https://example.invalid/module"):
            with self.subTest(revision=revision), self.assertRaises(ValueError):
                GO.qualify(revision)

    def test_no_go_draft_is_created_if_fresh_public_qualification_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            with (
                patch.object(GO, "workflow_guard", return_value="a" * 40),
                patch.object(GO, "all_releases", return_value={}),
                patch.object(GO, "qualify", side_effect=ValueError("download failed")),
                patch.object(GO, "gh") as write,
                self.assertRaises(ValueError),
            ):
                GO.handoff("stage-go-module", Path(directory))
            write.assert_not_called()

    def test_go_publication_requires_fresh_qualification_of_prepared_source(self):
        with tempfile.TemporaryDirectory() as directory:
            with (
                patch.object(GO, "workflow_guard", return_value="a" * 40),
                patch.object(GO, "all_releases", return_value={GO.TAG: {"draft": True}}),
                patch.object(GO, "verify_release", return_value="a" * 40),
                patch.object(GO, "qualify", side_effect=ValueError("test failed")),
                patch.object(GO, "gh") as write,
                self.assertRaises(ValueError),
            ):
                GO.handoff("publish-go-module", Path(directory))
            write.assert_not_called()

    def test_verify_only_rejects_a_tag_that_downloads_different_source(self):
        with tempfile.TemporaryDirectory() as directory:
            with (
                patch.object(GO, "public_metadata", return_value={"draft": False}),
                patch.object(GO, "verify_release", return_value="a" * 40),
                patch.object(GO, "qualify", return_value={"source_commit": "b" * 40}),
                self.assertRaises(ValueError),
            ):
                GO.handoff("verify-go-module", Path(directory))

    def test_go_creation_uses_bounded_readback_before_provenance_verification(self):
        actual = {"id": 1, "draft": True}
        with tempfile.TemporaryDirectory() as directory:
            with (
                patch.object(GO, "workflow_guard", return_value="a" * 40),
                patch.object(GO, "all_releases", return_value={}),
                patch.object(GO, "qualify", return_value={"source_commit": "a" * 40}),
                patch.object(GO, "tag_refs", return_value=[]),
                patch.object(GO, "gh") as write,
                patch.object(GO, "readback_release", return_value=actual) as read,
                patch.object(GO, "verify_release", return_value="a" * 40) as verify,
            ):
                result = GO.handoff("stage-go-module", Path(directory))
        read.assert_called_once_with(GO.TAG)
        verify.assert_called_once_with(actual)
        self.assertEqual(write.call_count, 1)
        self.assertEqual(write.call_args.args[:2], ("release", "create"))
        self.assertFalse(result["public_tag_verified"])

    def test_go_publication_rejects_changed_source_after_readback(self):
        with tempfile.TemporaryDirectory() as directory:
            with (
                patch.object(GO, "workflow_guard", return_value="a" * 40),
                patch.object(GO, "all_releases", return_value={GO.TAG: {"draft": True}}),
                patch.object(GO, "verify_release", side_effect=["a" * 40, "b" * 40]),
                patch.object(GO, "qualify", return_value={"source_commit": "a" * 40}) as qualify,
                patch.object(GO, "gh") as write,
                patch.object(GO, "readback_release", return_value={"draft": False}) as read,
                self.assertRaisesRegex(ValueError, "changed its prepared source"),
            ):
                GO.handoff("publish-go-module", Path(directory))
        read.assert_called_once_with(GO.TAG, published=True)
        self.assertEqual(write.call_count, 1)
        qualify.assert_called_once_with("a" * 40)


class HistoryRecoveryTests(unittest.TestCase):
    def test_source_pack_paths_reject_traversal_and_native_scorer_materialisation(self):
        for path in ("../source", "/absolute", "archive/../escape", "archive\\escape"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                HISTORY.safe_path(path)
        self.assertTrue(
            HISTORY.source_pack_member("archive/sas/NEP25/calculators/weights.sas7bdat")
        )
        self.assertFalse(
            HISTORY.source_pack_member("archive/sas/NEP25/calculators/Scorer_v4/model.pkl")
        )
        self.assertFalse(HISTORY.source_pack_member("archive/sas/NEP25/calculators/native.dll"))
        self.assertFalse(
            HISTORY.source_pack_member("power-platform/evidence/screenshots/operator.png")
        )

    def test_independent_bundle_restore_and_byte_tamper_rejection(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            donor = root / "donor"
            donor.mkdir()
            subprocess.run(
                ["git", "init", "--initial-branch=master", str(donor)],
                check=True,
                capture_output=True,
            )
            files = {
                "archive/sas/NEP25/calculators/weights.sas7bdat": b"synthetic fixture bytes",
                "archive/sas/NEP25/calculators/Scorer_v4/native.dll": b"synthetic native marker",
                "power-platform/evidence/screenshots/operator.png": b"synthetic private marker",
            }
            for name, content in files.items():
                path = donor / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
            HISTORY.git(donor, "add", ".")
            HISTORY.git(
                donor,
                "-c",
                "user.name=Synthetic fixture",
                "-c",
                "user.email=fixture@example.invalid",
                "commit",
                "-m",
                "Synthetic recovery fixture",
            )
            commit = HISTORY.git(donor, "rev-parse", "HEAD")
            tree = HISTORY.git(donor, "rev-parse", "HEAD^{tree}")
            refs = {
                "source_commit": commit,
                "refs": [
                    {
                        "source_ref": "refs/heads/master",
                        "object_sha": commit,
                        "commit_sha": commit,
                        "tree_sha": tree,
                    }
                ],
            }
            inventory = root / "refs.json"
            inventory.write_text(json.dumps(refs))
            manifest = {"source_commit": commit, "source_tree": tree}
            records = [
                {
                    "source_path": name,
                    "git_object": HISTORY.git(donor, "rev-parse", f"HEAD:{name}"),
                    "kind": "blob",
                    "size_bytes": len(content),
                    "source_sha256": hashlib.sha256(content).hexdigest(),
                }
                for name, content in files.items()
            ]
            bundle = root / "private.bundle"
            with (
                patch.object(HISTORY, "REF_INVENTORY", inventory),
                patch.object(HISTORY, "source_records", return_value=(manifest, records)),
            ):
                receipt = HISTORY.prepare(donor, bundle)
                with self.assertRaises(ValueError):
                    HISTORY.prepare(donor, bundle)
                restored = root / "restored-pack"
                verified = HISTORY.verify(bundle, receipt, restored)
                self.assertTrue(verified["independent_restore_verified"])
                self.assertFalse(verified["public_upload_permitted"])
                self.assertEqual(verified["verified_source_blobs"], 3)
                self.assertEqual(verified["materialised_source_pack_files"], 1)
                self.assertEqual(
                    (restored / next(iter(files))).read_bytes(), next(iter(files.values()))
                )
                self.assertFalse((restored / "power-platform").exists())
                bundle.write_bytes(bundle.read_bytes() + b"tampered")
                with self.assertRaises(ValueError):
                    HISTORY.verify(bundle, receipt)


if __name__ == "__main__":
    unittest.main()
