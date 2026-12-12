# MCHS validation transfer follow-up

Date: **13 December 2026**. Status: **receiving Julia qualification passed**.

[PR #180](https://github.com/edithatogo/dapane/pull/180) integrated the retained MCHS Julia qualification into Dapane.
The qualified candidate was `2d55eb137de439f054fa4f6b54873fc5494efad7` on base `ca20be9ea528f1aedaad9e0d96a468a269b55119`. The receiving merge
`b22505e66577e085da529d4fc83208413f160023` has both commits as parents and the same complete tree,
`d4b2a118f3b2dee9777772d1b34073dafd5afa59`. The [machine-readable record](validation-transfer.json) retains
candidate and receiving receipts separately.

The owner explicitly approved this exact PR in the ordinary ChatGPT conversation
on 13 December 2026, accepting its completed checks and automated review. The
[automated summary](https://github.com/edithatogo/dapane/pull/180#issuecomment-7652826239) reported no findings at the
candidate head. Formal GitHub reviews remained empty; no independent GitHub
approval is claimed. The normal merge used the approved head as its compare-and-swap
precondition. Repository protection remained unchanged.

This completes the bounded receiving Julia follow-up to the accepted source and
public-continuity migration. It does not complete every retained provider
validation surface or qualify a native release. The historical P1–P4 acceptance,
retirement packet and original metadata verification remain unchanged.

## Verified gap and correction

The donor's Julia workflows were preserved under `providers/mchs/.github/` as
historical records. They are not active Dapane workflows. Their root-relative
Git tree selectors and the installed helper's `subdir="julia-binding"` also do
not identify Dapane's package at `providers/mchs/julia-binding`.

The receiving [installed-consumer](../../../.github/workflows/mchs-julia-qualification.yml),
[registry/history](../../../.github/workflows/mchs-julia-registry-history.yml) and
[synthetic-transfer](../../../.github/workflows/mchs-julia-synthetic-transfer.yml)
workflows use explicit provider paths and bind their receipts to the actual
receiving commit and package tree. Existing historical
workflow files remain unchanged. Package names, UUIDs, versions, the registered
0.1.0 tree, native calculations and compatibility/rollback assertions remain
unchanged. The installed helper's donor-compatible argument form is retained;
the receiving workflow supplies its subdirectory explicitly.

## Actual receiving qualification

All **48 receiving check runs passed**, with zero skipped, failed or pending
checks, at `b22505e66577e085da529d4fc83208413f160023`. The active main ruleset required these contexts:

- [offline-ai-security / offline-security](https://github.com/edithatogo/dapane/actions/runs/49036641257/job/150832958009): success, GitHub Actions app 15368.
- [validate](https://github.com/edithatogo/dapane/actions/runs/49036641000/job/150832957432): success, GitHub Actions app 15368.
- [privacy-and-secrets](https://github.com/edithatogo/dapane/actions/runs/49036641015/job/150832957260): success, GitHub Actions app 15368.

The candidate separately had 32 successful checks and ten conditional skips.
Those skips remain skips; candidate results are not substituted for receiving
results. The final exact receiving-check inventory is retained in the structured
record. This documentation reconciliation records that runtime revision; it does
not claim another runtime qualification for a later documentation-only commit.

### Installed Julia on three platforms

[Run 49036641014](https://github.com/edithatogo/dapane/actions/runs/49036641014)
passed on Linux/Julia 1.11.9, macOS/Julia 1.13.4 and Windows/Julia 1.13.4.
Each receiving ZIP was downloaded, its size and SHA-256 checked against GitHub
metadata, and its nine explicitly allowed text files inspected.

| Platform | Successful job | Text artifact | Verified ZIP SHA-256 |
| --- | --- | --- | --- |
| linux | [150832958870](https://github.com/edithatogo/dapane/actions/runs/49036641014/job/150832958870) | [16642494192](https://github.com/edithatogo/dapane/actions/runs/49036641014/artifacts/16642494192) | `c1079e7fec4939d8b41e9fb5b49b1f6096d4b0c9a2dd56d5257adac99eb3fad8` |
| macos | [150832958893](https://github.com/edithatogo/dapane/actions/runs/49036641014/job/150832958893) | [16643303821](https://github.com/edithatogo/dapane/actions/runs/49036641014/artifacts/16643303821) | `efaf91cc6e7b2ea26eedd57aa0fc9296971a681b81731220423ab9fc66ab8060` |
| windows | [150832958546](https://github.com/edithatogo/dapane/actions/runs/49036641014/job/150832958546) | [16643860659](https://github.com/edithatogo/dapane/actions/runs/49036641014/artifacts/16643860659) | `40cdb5c6fed31bd08f58a8447eb3c655531869f2a752832cd785db018394d424` |

All three receipts bind receiving revision `b22505e66577e085da529d4fc83208413f160023` and Julia tree
`96a3421f8d56ba2894ba57c9241d55ade88e9f20`. Each passed guard tests 24/24, installed contracts 25/25,
runtime defaults 4/4, bootstrap/diagnostics 16/16, batch/tabular 20/20 and
scalar-stream tests 10/10. Baseline and rollback each passed 13/13; the original
registered tree `bb22d4bd44689549064bd441092fd540b5d852cf` and exact Project/Manifest
bytes were restored. Staging and installed native digests agree for each platform;
the structured record retains their observed values.

Native libraries and their staging archives remained on ephemeral runners.
Only text receipts were inspected here. These compatibility and same-job staging
results do not prove linked-library closure, SPDX/notice completeness, rights
acceptance or separate-runner transport of actual compiled libraries.

### Disposable registry/history and fixed synthetic transfer

- [Registry/history run 49036640970](https://github.com/edithatogo/dapane/actions/runs/49036640970)
  passed all four routes: original, relocated old release, relocated candidate
  and restored original. Artifact [16643322819](https://github.com/edithatogo/dapane/actions/runs/49036640970/artifacts/16643322819)
  has verified ZIP SHA-256 `9d89c6910907b993e1d117c6e854733e7b3add341e5a1b0e3c9a85dd65e66c2b`.
  Each route used an isolated depot with the package server disabled and loaded
  its exact expected UUID, version and tree. Original tag and ancestry checks
  passed. This was a disposable rehearsal; no production registry was changed
  and no original history was imported into Dapane.
- [Synthetic run 49036641007](https://github.com/edithatogo/dapane/actions/runs/49036641007)
  passed separate producer job 150832957350 and consumer job 150833036460.
  Producer artifact 16642464685 and consumer artifact 16642802903 had their
  outer ZIP digests verified. The retained verifier independently accepted the
  fixed-text inner archive with SHA-256
  `46c36b811821b033a285c6205f7385d2c409a834a267665913695a6eec53a249` and returned
  exactly the hosted consumer receipt. Actual native transport remains held.

No previously successful job was rerun manually. These are the first workflow
attempts automatically triggered by the receiving merge.

## Registered repository pin refresh

The strict rehearsal main pin advances from `5a7851d20f6f8f8fa39ff0519563b0412811c3a4`
to `6be2560f1b8068104286797c67335d89e10a580d`. The [public comparison](https://github.com/edithatogo/NationalWeightedActivityUnitWrapper.jl/compare/5a7851d20f6f8f8fa39ff0519563b0412811c3a4...6be2560f1b8068104286797c67335d89e10a580d)
is one accepted security-maintenance commit affecting only Dependabot, privacy
workflow and pre-commit configuration. The old head is its ancestor. The
registered `v0.1.0` annotated tag remains `b351c6ed230d164e37a608d6c3764e9efd72e11b`,
its commit remains `56ddec5ae29513e80717d4625f82c024a211c949`, and its package tree
remains `bb22d4bd44689549064bd441092fd540b5d852cf`. Exact tag, tree, ancestry and
main assertions remain enabled. The receiving rehearsal recorded above executed
against these pins. It did not import original history or alter General.

## Historical local preparation evidence — 12 December 2026

- All 61 MCHS tooling tests pass, including ten receiving-layout,
  no-side-effect preflight, immutable-action and artifact-boundary guards.
- The original nine guards reject the committed baseline: its receiving workflows are
  absent and its shell helper has no safe preflight. The legacy rehearsal was
  not executed during this negative check.
- Actionlint 1.7.12 accepts all three new receiving workflows and the updated
  provider workflow.
- The receiving Rust toolchain is selected explicitly with `RUSTUP_TOOLCHAIN`,
  so the inherited root toolchain cannot silently override the recorded request.
  Provider CI also watches all new workflow and guard paths. These assertions
  failed before the fixes and passed afterwards.
- Ruff 0.17.6 lint and format checks pass for the new Python guards.
- Bash syntax validation and `--inputs-only` pass. The latter works from both
  the repository root and an unrelated working directory without creating an
  evidence directory, cloning, running Julia or accessing a registry.
- The complete source ledger verifies all 7,765 donor entries and 1,741
  receiving files: 1,733 imports, 98 documented adaptations and eight additions.
  The extra addition is the qualification-path helper. The source donor/tree
  identities and original source digests are preserved.

The earlier local environment lacked Julia and PowerShell. Those local limits
remain historical facts; the hosted receiving jobs above supply the later runtime
and platform evidence. Documentation reconciliation uses the Conductor validator
and scoped invariant/diff checks, without repeating the installed proofs.

## Remaining scope

Broader retained validation remains with its existing receiving owners:

| Remaining scope | Existing record and boundary |
| --- | --- |
| Full provider Python/native-extension suite, property checks, CLI/MCP promotion, hardware and other platform workflows | [#149](https://github.com/edithatogo/dapane/issues/149); these historical checks are not made active or declared passing by the Julia follow-up |
| Security, privacy and coverage follow-up | [#148](https://github.com/edithatogo/dapane/issues/148); successful current gates do not close every inherited criterion |
| Withheld Power Platform operational evidence | [#167](https://github.com/edithatogo/dapane/issues/167); retain the rejecting tests and the authorized evidence boundary |
| Capability/year/stream support truth | [#174](https://github.com/edithatogo/dapane/issues/174) and [#175](https://github.com/edithatogo/dapane/issues/175); source preservation is not new calculator acceptance |
| Native redistribution, rights and notices | [#142](https://github.com/edithatogo/dapane/issues/142); no new native publication or rights determination |

The inherited regression record remains 858 passes, three failures, 17 skips
and three collection errors for the stated receiving comparison. The optional
`_rust` extension and withheld operational evidence remain explicit. This
follow-up does not weaken those tests, promote acute-2026 aliases, change
numerical rules or claim complete validation of every preserved capability.

Dependency exposure and remediation also remain with
[#143](https://github.com/edithatogo/dapane/issues/143). The completed Julia
follow-up does not close those owner-held requirements.
