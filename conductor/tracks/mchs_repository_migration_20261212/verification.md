# Migration verification and retirement receipt

Qualification date: **12 December 2026**. Source import and bounded runtime
verification have been executed. Receiving integration and retirement are still
open in [PR #141](https://github.com/edithatogo/dapane/pull/141).

| Check | Observation |
| --- | --- |
| MCHS source | `269d6441bcf45d516cf7c76e12066ce068f6900f`, public, unarchived |
| Dapane baseline | `d291ef20e48938692ef0712df04d8d69211e16a4`, public, unarchived |
| Source scope | 7,765 tracked entries including one gitlink; 1,733 source files imported, 73 deliberately changed, six added; 1,739 receiving files |
| External source archive | 6,020 files / 1,240,166,944 bytes, including the original Excel workbook, inventoried rather than republished |
| Operational records | Eight screenshots withheld; 35 text files sanitised with original source hashes retained |
| Open donor work | 36 issues and all 24 current comments preserved; no open PRs at initial inspection; handoff PR #438 subsequently opened |
| Destination protection | PR required; offline security, Conductor validation and privacy checks required; no bypass |
| Existing required security check | Baseline run 48912525744 failed; investigation required before merge |
| Source inventory verification | All receiving hashes/modes, declared changes/exclusions and the complete pinned donor tree verified |
| Installed Python | Fresh CPython 3.15.2 consumer, 17 hash-locked binary dependencies, 85 installed package files match wheel; 10 tests passed, zero skipped |
| Rust | 64 bounded CPU/library/contract tests passed using Rust 1.99.1; optional Python native extension not qualified |
| Go | Go 1.27.5 module tests passed after module/import path migration |
| Integrity/qualification guards | 16 tests passed, including tamper, unrecorded tracked files, symlink, empty suite, archive payload and dependency-drift rejection |
| Release recovery | All 16 published assets / 879,934 bytes downloaded locally; reported sizes and SHA-256 hashes matched; five checksum-file targets verified |
| Full Python regression | Receiving 858 passed, three failed, 17 skipped, three collection errors; donor 850 passed, one failed, 17 skipped, three errors |

`ready_to_archive: false`

`ready_to_make_private: false`

## What the checks establish

The complete [source manifest](source-manifest.json) records each donor entry's
Git object, source SHA-256, mode, size and disposition. Receiving changes have
explicit reasons and new content digests. The
[source binding](evidence/source-binding.json) binds the provider Git tree to
the retained local evidence. These are precommit local checks; hosted results
must be read back for the actual PR head before integration.

The [installed receipt](evidence/installed-python.json) verifies the package
outside the checkout with `python -I`, cleared source-root configuration, an
empty working directory and exact installed-byte comparisons. Independent
synthetic cases cover separate activity/currency outputs, missing/invalid terms,
classification editions, unavailable source tables, scorer import, CLI contract
and MCP identities. No source archive or donor checkout was used for this test.

The [command record](evidence/provider-verification.json) retains the actual
commands and outcomes; [Rust output](evidence/rust-contracts.log) and
[guard output](evidence/verification-guards.log) retain execution detail. The
runtime lock changes only NumPy 2.4.6 to 2.5.5 and PyYAML 6.0.3 to 6.0.4 for
available CPython 3.15/Linux binary wheels. Original `uv.lock`, optional privacy
tooling constraints, public names and package versions remain unchanged.

The full [regression comparison](evidence/full-regression-comparison.json) uses
the original donor archive as an explicitly external source pack. Ten new
migration tests pass. The receiving run has two additional failures because
operational screenshots are intentionally withheld. The inherited native
failure and three collection errors require the absent optional `nwau_py._rust`
extension. Numerical expectations and skip conditions were not changed.
**The full suite is not green.** Retain that distinction from the passing bounded
installed/Rust/Go qualification; no whole-calculator, clinical or deployment
promotion is implied.

## Remaining blockers and next actions

| Gate | Current evidence and required action |
| --- | --- |
| Protected merge | The required baseline [offline-security job](https://github.com/edithatogo/dapane/actions/runs/48912525744/job/150431258251) fails during review of the scanner image, before Dapane scanning. A qualified scanner repair is required; the gate is preserved. Verify the new PR's own checks and merge only when permitted. |
| Existing dependency assurance | Baseline [supply-chain job](https://github.com/edithatogo/dapane/actions/runs/48912525402/job/150431438409) reports serde_json advisories. Existing PR #140 also needs inventory/notice/lock reconciliation; this source migration does not mark it resolved. |
| Native/package scope | Preserve open MCHS #432 component-rights qualification, the native Python distribution-name collision and optional native-extension host qualification. Moving source does not authorise new native release claims. |
| Public releases and sources | Local recovery is verified; no new public release mirror or independently hosted raw-source store has been established. Migrate the existing release URLs and checksum-verified source restoration before privacy. |
| Docs and publishers | Existing GitHub Pages, registry/source links, Go tags and Conan/vcpkg download recipes still need an accepted public successor. Source metadata edits do not update already-published packages. |
| History and consumers | All branch/tag identities and open work are retained. Keep the donor intact, resolve active maintenance registration and final consumer/readback checks, and verify durable recovery before cutover. |
| Donor handoff | [MCHS PR #438](https://github.com/edithatogo/mchs/pull/438) announces the move and preserves compatibility/retirement gates; read back its checks before integration. |

The [issue/release and consumer inventory](inventory/issues-and-releases.md),
[release recovery receipt](inventory/release-recovery.json) and
[history inventory](inventory/source-and-history.md) provide the exact source
identities. All 36 open items remain active scope in the receiving migration
backlog; none is closed merely because its source moved. Private external
references and the sanitisation replacement map are not republished.

Both readiness flags remain false. Making the donor private would remove public
access to old source/release/evidence URLs, while archiving it would prevent
normal maintenance and updates. Keep it public and writable during the remaining
cutover. The user retains the final settings changes after these gates pass.
