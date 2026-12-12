# MCHS validation transfer follow-up

Date: **12 December 2026**. Status: **local candidate prepared; hosted qualification pending**.

The accepted source migration and bounded Python/Rust/Go qualification at
`ca20be9ea528f1aedaad9e0d96a468a269b55119` remain the baseline. This follow-up
addresses retained Julia qualification in the existing migration and
[testing lane #149](https://github.com/edithatogo/dapane/issues/149). It does not
repeat the source import or change the accepted public-continuity and retirement
records. The [machine-readable record](validation-transfer.json) separates
existing main results from this candidate's unexecuted hosted checks.

## Verified gap and correction

The donor's Julia workflows were preserved under `providers/mchs/.github/` as
historical records. They are not active Dapane workflows. Their root-relative
Git tree selectors and the installed helper's `subdir="julia-binding"` also do
not identify Dapane's package at `providers/mchs/julia-binding`.

The receiving entry points below use explicit provider paths and bind their
receipts to the actual receiving commit and package tree. Existing historical
workflow files remain unchanged. Package names, UUIDs, versions, the registered
0.1.0 tree, native calculations and compatibility/rollback assertions remain
unchanged. The installed helper's donor-compatible argument form is retained;
the receiving workflow supplies its subdirectory explicitly.

| Retained validation | Receiving entry point | Candidate status |
| --- | --- | --- |
| Three-platform installed Julia, C ABI staging, package tests, runtime defaults and exact baseline rollback | [MCHS Julia qualification](../../../.github/workflows/mchs-julia-qualification.yml) | Linux 1.11.9, macOS 1.13.4 and Windows 1.13.4 configured; hosted results pending |
| Four isolated registry/history configurations | [MCHS Julia registry/history](../../../.github/workflows/mchs-julia-registry-history.yml) | Receiving paths corrected; full disposable rehearsal not executed in this follow-up |
| Fixed synthetic producer-to-consumer transfer | [MCHS Julia synthetic transfer](../../../.github/workflows/mchs-julia-synthetic-transfer.yml) | Separate jobs and digest checks retained; hosted results pending |

The installed workflow qualifies the receiving candidate against its registered
baseline. It does not repeat the separate NwauCore maintenance proof. Native
libraries and their temporary staging archives remain on the ephemeral runner;
the artifact upload lists nine text receipts explicitly. Registry receipts also
use an explicit text-file list. The transport workflow can upload only its fixed
synthetic fixture and its receipt. No release, deployment, production registry
change, actual history import or consumer repin is introduced.

## Registered repository pin refresh

The strict rehearsal main pin advances from `5a7851d20f6f8f8fa39ff0519563b0412811c3a4`
to `6be2560f1b8068104286797c67335d89e10a580d`. The [public comparison](https://github.com/edithatogo/NationalWeightedActivityUnitWrapper.jl/compare/5a7851d20f6f8f8fa39ff0519563b0412811c3a4...6be2560f1b8068104286797c67335d89e10a580d)
is one accepted security-maintenance commit affecting only Dependabot, privacy
workflow and pre-commit configuration. The old head is its ancestor. The
registered `v0.1.0` annotated tag remains `b351c6ed230d164e37a608d6c3764e9efd72e11b`,
its commit remains `56ddec5ae29513e80717d4625f82c024a211c949`, and its package tree
remains `bb22d4bd44689549064bd441092fd540b5d852cf`. Exact tag, tree, ancestry and
main assertions remain enabled. This public metadata check does not execute the
rehearsal, import history or alter General.

## Local evidence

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

These checks establish source/configuration integrity. Julia and PowerShell are
unavailable in the local environment, so the Julia helper tests, native build,
installed consumer, registry rehearsal and hosted transfer have not been run.
There is no candidate runtime acceptance receipt yet.

## Acceptance still required

After the candidate is published through an authorized route, retain its exact
head and receiving base, the source/package-tree/native digests, and actual job
and artifact results. Require all three installed Julia jobs, all four isolated
registry configurations, the separate synthetic producer/consumer and the
applicable ordinary checks to pass. Preserve failures and skips as observed.
Following an authorized reviewed integration, qualify the receiving main rather
than reusing the earlier donor or candidate result as its acceptance.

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
