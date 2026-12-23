# Migration verification and retirement receipt

Decision date: **12 December 2026**. The maintained MCHS provider is accepted in
Dapane. Historical downloads, the Go module, rendered documentation, receiving
issues and external guidance have completed their public handover.

**Retirement decision:** `ready_to_archive: true` and
`ready_to_make_private: true`, effective only after the central registry and its following exact-source
policy qualification are accepted, and this final receipt and the two recipe
URL changes are accepted on protected Dapane `main` with the required checks. The [machine-readable decision](continuity/retirement-readiness.json)
records the evidence and this acceptance condition. An unmerged copy of this
receipt is not the go-ahead. The owner retains both repository-setting changes;
MCHS was still public and unarchived at the final donor observation.

## Accepted source and qualification

| Surface | Accepted result and evidence |
| --- | --- |
| Original MCHS source | `269d6441bcf45d516cf7c76e12066ce068f6900f`; every tracked entry has an explicit disposition in the [source manifest](source-manifest.json). |
| Receiving migration | [PR #141](https://github.com/edithatogo/dapane/pull/141) merged at `d28dfdb01a53e7cd3e1bdef451d16d1b3cfa4a98`, preserving the exact qualified `819718c` tree and ancestry. All 41 candidate checks completed: 38 successful and three conditional skips. [Hosted qualification](evidence/hosted-integrated-migration-819718c.json) |
| Publication repair | [PR #178](https://github.com/edithatogo/dapane/pull/178) merged at `424d059faa6efeb39692d8ad84e0441921d6a9fb` after 23 successful checks and ten conditional skips. [Exact candidate receipt](evidence/hosted-release-readback-repair-4852ebc.json) |
| Accepted-main gates | Required offline security, Conductor validation and privacy checks passed on both [d28dfdb](evidence/accepted-main-d28-required-gates.json) and [424d059](evidence/accepted-main-424-required-gates.json). The final packet must pass its own checks. No protection or scanner gate was bypassed. |
| Source accounting | 7,765 donor entries including one gitlink; 1,733 imported source files, 95 deliberately adapted files and seven additions, giving 1,740 receiving files. The final two adaptations change verified download URLs only. Original source hashes are retained. |
| Installed Python | Ten installed tests with zero skips; all 85 installed package files and 17 locked dependencies verified in an isolated CPython 3.15.2 consumer. G's hosted provider checks passed. |
| Rust and Go | 64 bounded Rust library/contract tests and Go wrapper tests passed. The public Go tag separately passed fresh anonymous consumer verification. Optional native-extension qualification is not implied. |
| Final readback repair | The Go tag verifier tolerates only temporarily absent post-publication reads; visible wrong identity, provenance and duplicate refs still fail. Six added controls give 28 continuity tests and 51 combined migration guards. [Repair receipt](evidence/go-tag-visibility-repair.json); [unchanged pinned SAST](evidence/go-tag-readback-pinned-sast.json) reports zero findings/errors/parser failures on both changed files. |
| Security and privacy | G's downloaded hosted offline artifact was independently digest- and manifest-verified. Its privacy gate had zero blockers, one exact reviewed synthetic finding, 54 exact numeric reviews, 1,155 advisories and seven skipped files. Coverage is explicitly incomplete; a passing gate is not a claim that every byte was independently reviewed. |

## Completed public continuity

| Handover | Executed result |
| --- | --- |
| Historical releases | Five public `mchs-legacy-*` releases, all 16 original assets and 879,934 bytes. Every anonymous successor download matches its recorded size and SHA-256. Original filenames, notices and checksums are retained. [Publication receipt](continuity/historical-releases-public.json); [successful run](https://github.com/edithatogo/dapane/actions/runs/48959921727) |
| Conan and vcpkg | Both source-r2 URLs point to the verified Dapane release. SHA-256 and SHA-512 are unchanged. All 16 public assets were rechecked before editing; both changed provider hashes and the manifest shard were updated. [Recipe cutover](continuity/recipes-public-cutover.json) |
| Public Go module | `github.com/edithatogo/dapane/providers/mchs/bindings/go@v0.1.0`, source `424d059`, public prerelease/tag verified. Fresh local and hosted receipts are byte-identical and verify the original MIT notice, tests and synthetic CLI. [Hosted receipt](continuity/go-module-public-hosted.json); [run](https://github.com/edithatogo/dapane/actions/runs/48960363143) |
| Public documentation | [Dapane MCHS guides](https://edithatogo.github.io/dapane/mchs/) deployed from accepted `d28dfdb`. All 307 built files, 138 HTML files and 9,994 local path targets were checked; eleven anonymous public samples and the build manifest match the trusted same-run artifacts. [Independent verification](continuity/pages-published-verification.json) |
| External guidance | [Homebrew #11](https://github.com/edithatogo/homebrew-mchs/pull/11) merged at `54b5ff3`; [NwauCore.jl #14](https://github.com/edithatogo/NwauCore.jl/pull/14) at `acc17c2`. Exact final blobs and six public receiving links verified; package identities and downloads are unchanged. [Acceptance receipt](continuity/external-consumers-merged.json) |
| Maintenance ownership | [Repository Standards #430](https://github.com/edithatogo/repository-standards/pull/430) records MCHS as unsupported, historical and superseded, and moves its quality issue pointer to [Dapane #148](https://github.com/edithatogo/dapane/issues/148). The [central acceptance receipt](continuity/central-retirement.json) records the protected registry integration and subsequent [exact-source policy qualification #431](https://github.com/edithatogo/repository-standards/pull/431). |
| Open work | All 36 receiving issues #142–#177 and all 24 dated, attributed comment snapshots verified. Donor issues were neither changed nor closed. [Issue handoff](inventory/issue-handoff.md) |
| Donor notice and reconciliation | [MCHS #438](https://github.com/edithatogo/mchs/pull/438) merged at `223dd2be45d89bf42d1bcb135eff0aaa8c03897b`; all six workflows passed. The [final donor reconciliation](continuity/donor-final-reconciliation.json) verifies refs, issues/comments, releases/assets and the original accepted source. |

Central acceptance followed its existing linear-history process: source-only
#430 received `6adc694`, then #431 pinned that actual ancestor and passed all
12 checks, including both complete image qualifications. Final main `a8fdc929`
has the exact qualified candidate tree; the unchanged selector resolves
`6adc694`. Branch protections, source selection, scanners and consumer pins were
not weakened or bypassed. The central receipt distinguishes actual job/step
success from artifact metadata that was not independently downloaded. The
[final central-main readback](continuity/central-retirement-postmerge-checks.json)
subsequently completed with 16 successful checks and three expected observer
skips; its protection remained unchanged.

The [publication run record](continuity/publication-runs.json) retains two real
failures. The initial historical staging read missed a newly created empty
draft; PR #178 repaired bounded release readback, and subsequent staging and
publication succeeded. The first Go publication created the correct public
release/tag but its immediate anonymous tag lookup was empty. Publication was
not repeated. Fresh local and hosted read-only checks then passed, and the final
packet adds bounded absent-tag readback. Neither failed run is relabelled green.

## Retained history and limits

Keep MCHS intact as the private archived recovery origin. Independent local
restoration verified 48 refs, every one of the 7,764 original regular files and
`git fsck --full --strict`. A privately restored 976-file selected source pack
reproduced three retained acute-2025 synthetic cases without a donor checkout or
network. [History receipt](continuity/history-recovery-local.json);
[source-pack check](continuity/source-pack-calculator-check.json).

The extra bundle is transient: `durable_backup_verified: false`. Making the
intact donor private and archived retains its authorised history; this decision
does not authorise deleting it or claim a separate durable backup. Git bundles
do not include the separate Conductor submodule repository, all GitHub-native
records or Actions logs. Those historical records remain with the retained
repository. Required public work and provenance have receiving copies.

The external raw-source archive has 6,020 files / 1,240,166,944 bytes and is
inventoried rather than republished. Eight operational screenshots remain
withheld, and 35 copied text files are sanitised. Original source identities
remain recorded. Source rights, component licences and calculator/year support
boundaries are unchanged.

**The broad Python regression suite is not fully green.** The recorded donor
run had 850 passes, one failure, 17 skips and three collection errors; the
receiving run had 858 passes, three failures, 17 skips and three collection
errors. The optional `nwau_py._rust` gap is inherited, and two additional failures
relate to deliberately withheld operational screenshots. The passing installed,
Rust and Go results qualify only their stated bounded surfaces. This migration
makes no new whole-calculator, clinical or native-distribution claim.

New native delivery and its rights/notices/platform criteria remain in
[Dapane #142](https://github.com/edithatogo/dapane/issues/142), together with the
inherited native package-name collision and other feature work. Historical
asset recovery is not a new binary build. ConanCenter and vcpkg submissions
remain closed/unmerged; URL continuity is not registry or platform acceptance.

Old MCHS source, issue, Pages, release and Go module URLs are not guaranteed
public redirects after privacy. Known active uses have public successors. Go
consumers must update their import prefix. Immutable published metadata and
historical references retain their original meaning, with authorised recovery
through the donor. The independent [completeness review](evidence/retirement-completeness-review.json)
found no additional migration blocker beyond the cutover gates now recorded
above; its earlier pending-state statements are historical checkpoints.

## Owner action after final acceptance

Once the final packet is on protected `main` and its required checks have
passed, the owner can change MCHS to **private**, then **archive** it. Keep the
repository and its history; continue maintenance, new issues and feature work
in Dapane. No donor visibility or archive setting was changed during execution.
The readiness decision is scoped to the inventoried consumers and retained
recovery arrangement, not universal compatibility for unobserved external users.

## Historical qualification record

The following is the preserved pre-integration working record. Its future-tense
steps, pending gates and false readiness statements describe those earlier
checkpoints, not the completed decision above. Original evidence files retain
their recorded heads, counts and limitations; they are not rewritten to imply
later qualification.

### What the checks establish

The complete [source manifest](source-manifest.json) records each donor entry's
Git object, source SHA-256, mode, size and disposition. Receiving changes have
explicit reasons and new content digests. The initial
[source binding](evidence/source-binding.json) binds the original imported provider
Git tree to its retained local evidence. It remains an immutable historical
receipt. The [security-repair binding](evidence/security-repair-binding.json)
records the subsequent repaired provider and fresh installed-package check.
These are precommit local checks; hosted results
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

### Remaining blockers and next actions

| Gate | Current evidence and required action |
| --- | --- |
| Protected merge | [Standards PR #427](https://github.com/edithatogo/repository-standards/pull/427) adds an immutable Dapane scanner route and exact numerical-data reviews. Fresh central image qualification, receiving pins and passing checks remain required. Existing protection is unchanged. |
| Existing dependency assurance | [PR #140](https://github.com/edithatogo/dapane/pull/140) merged at `c5d1f24ffdb55c65e74dec35cc87314157c56fe0` after all 37 checks completed without failure, including the required offline scan. The integrated migration preserves those changes. Static v1.4 separately receives the three MCHS notice files and passes all 16 qualification checks at `1eb36b7`. |
| Native/package scope | Preserve open MCHS #432 component-rights qualification, the native Python distribution-name collision and optional native-extension host qualification. Moving source does not authorise new native release claims. |
| Public releases and sources | All 16 historical assets are locally verified and a bounded five-release mirror workflow is prepared. Fresh private history restoration checked 48 refs and all 7,764 donor blobs; a selected 976-file source pack reproduced three synthetic calculator cases. The retained intact donor remains the durable private recovery origin. Public release publication/readback is still required. |
| Docs and publishers | The receiving front door, fixed Go tag workflow and external consumer patches are prepared. A fresh anonymous module fetch must verify the final receiving source and its original MIT notice. Conan/vcpkg download URLs change only after anonymous mirror readback. Immutable published packages retain historical metadata; known active download routes require current verification. |
| History and consumers | All branch/tag identities and open work are retained. Keep the donor intact, resolve active maintenance registration and final consumer/readback checks, and verify durable recovery before cutover. |
| Donor handoff | [MCHS PR #438](https://github.com/edithatogo/mchs/pull/438) merged at `223dd2be45d89bf42d1bcb135eff0aaa8c03897b`. All six workflows passed. The commit changes only README and the new handoff page; the pinned provider source remains `269d6441bcf45d516cf7c76e12066ce068f6900f`. |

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

### First hosted review and corrective verification

The initial receiving commit `2e0f12baff6dbac73ac4bb53b84fb68fdaadb47c`
exposed eight CodeQL findings in inherited host classification, year-to-path
lookup and endpoint diagnostics. The [finding record](evidence/security-repair.json)
retains the exact alerts, bounded reproductions, repairs and path hashes.
79 focused tests passed with no skips; the fixes do not change numerical formulas.
Hosted CodeQL must verify the amended commit before closure is claimed.

The repaired wheel was rebuilt and reinstalled with the same hash-locked runtime.
The [fresh installed receipt](evidence/installed-python-security-repair.json)
records ten passing tests, no skips and 85 installed package files matching the
new wheel. The original whole-suite regression remains historical evidence for
the initial import, not a claim that the entire repaired suite is green.

The first hosted run also found a job-level `runner.temp` context error in the
new MCHS workflow and three stale mirrored project notices. The runtime context
is now set at step level, and the notices match the project notice. Local
actionlint and the 67 release-assurance tests passed. Hosted execution remains
a separate gate. Shared privacy and offline-image review findings are being
repaired centrally without disabling the checks.

### Hosted provider and continuity follow-through

The [actual hosted provider receipt](evidence/hosted-provider-1145770.json)
binds commit `11457701a8d422659deadae8881d74ff819b147b` to passing installed
Python, Rust and Go jobs. The downloaded Python and Rust artifacts were
independently checked against GitHub's ZIP digests. Python reproduced all ten
installed cases with zero skips and 85 exact package files; Rust passed 64 tests.
These receipts qualify that recorded head, not later continuity changes.

Seven of the eight initial CodeQL findings cleared. The remaining logging trace
originated in a strictly boolean local variable whose name triggered the secret
heuristic. The [follow-through record](evidence/logging-followthrough.json)
records the trace and bounded naming refinement, with six additional false and
nonboolean cases. Input/output contracts and the strict `is True` check are
preserved; fresh CodeQL must confirm the final receiving bytes.

The [continuity guide](../../../docs/mchs/continuity.md) describes the fixed
release and Go operations, source restoration and external handoff. Sixteen
continuity tests passed in independent review and all 32 migration tooling tests
passed together. The [independent review](evidence/continuity-independent-review.json)
binds the reviewed workflow, scripts, plan, tests and exact nested Go MIT notice.
Actionlint and Conductor validation also passed. A prepared operation is not
evidence of publication: protected-main execution and anonymous readback remain
open. Neither retirement flag changes at this checkpoint.

### Integrated receiving candidate and publication preparation

Dependency/security PR #140 is merged with its original source ancestry. Its
[actual offline receipt](evidence/dependency-hosted-security-db540e6.json) binds
the reviewed image, policy, manifest, vulnerability disposition and consumer scan
to `db540e6`. All 37 receiving checks completed with no failing or pending check.
The migration integration at `64088dc` receives those exact dependencies while
retaining the MCHS project notices. Protocol v1.4 at `1eb36b7` independently passed
all 16 qualification checks, 32 tests with zero skips, 24 cases and 24 paired
comparisons; verification checked 144 pairs and 70 distinct request/report
combinations. The CLI byte hash is unchanged from v1.3. The
[complete static receipt and bundle](../../../benchmarks/static/evidence/protocol-v1.4-1eb36b7-qualification.json)
preserve the limitations and exact runtime identity.

CodeQL at `b0334e3` reports no new alerts. The hosted provider again passed the
32 then-current guard tests, all ten installed cases and Rust/Go checks. The
current integrated source now passes 39 migration/continuity/documentation
guard tests; final-head hosted qualification remains separate.

All [36 receiving issues](inventory/issue-handoff.md) are open and independently
read back. Twenty-four comments are retained as dated, attributed snapshots.
Native rights/notice work is now [Dapane #142](https://github.com/edithatogo/dapane/issues/142);
its acceptance criteria and the other inherited features remain open. Completing
this repository migration does not require a new native distribution.

The [Pages build receipt](continuity/pages-local-build.json) records 137 generated
routes plus one 404 alias, 307 staged files and 9,994 validated local links.
[Independent review](evidence/pages-independent-review.json) verified all 307 artifact hashes and seven negative/positive controls. The receiving workflow
binds its public readback to the same-run build receipt digest.
[Publication instructions](continuity/docs-pages.md) require Pages source
configuration, accepted-main manual deployment and anonymous byte readback.
The recorded pre-cutover destination remains 404; deployment is not yet claimed.

The [mutable support metadata receipt](evidence/mutable-support-metadata.json)
records seven bounded metadata files, preserved package IDs/versions/checksums
and no registry publication. Homebrew #11 and NwauCore.jl #14 remain draft
handoffs until their receiving main links resolve. Both retirement flags remain
false pending protected migration acceptance and the public cutover.

### Exact submitted history for the privacy gate

The final candidate `21f74d9` passed hosted CodeQL, the MCHS provider jobs,
documentation build and integrated static qualification. Its privacy failure
was reproduced as a generated-merge-only duplicate of an already reviewed
synthetic identifier: the exact same complete file blob and value hash occurred
at GitHub's temporary merge commit. The [paired replay](evidence/privacy-history-head.json)
uses the unchanged pinned policy and Gitleaks binary. The submitted head passes
with one detected/one reviewed nonsecret record; the generated merge adds one
unreviewed occurrence of those same bytes. The caller now explicitly checks out
the submitted PR head, retaining the declared base and complete history. No
scanner, rule, detector or review registry is weakened. The receiving head also
preserves the two accepted genomics container updates from main `99948a3`.
Final hosted qualification of that exact candidate remains required.

The [Pages console follow-up](evidence/pages-console-boundary.json) retains all
verification functions and complete receipt serialization, while emitting only
fixed completion messages to routine logs. All seven Pages rejection tests and
the unchanged pinned SAST rules pass for that verifier.

The [tenant redaction follow-up](evidence/tenant-redaction-continuity.json) replaces
one already-synthetic historical tenant value with an explicit redaction marker.
Its consumers do not require a UUID shape; the blocked sign-in status and all
five false readiness claims are unchanged. Fourteen focused probes and both
exact-candidate/permanent-merge history scans pass without a new exception.

The [08:58 UTC donor reconciliation](continuity/final-donor-reconciliation.json)
confirms 17 heads, six tags, zero open PRs, all 36 issue originals and 24 comment
originals, and all five published releases/16 assets. The sole release-metadata
difference is one handoff-PR line added to the empty unpublished v0.2.3 draft;
removing that line restores its original body hash. The donor remains public
and unarchived. This observation does not complete the outstanding public cutover.

The [independent rebuilt-package check](evidence/parser-installed-verification.json)
qualifies the TypeVar syntax repair: all 85 package files match the source and
installed wheel, all 17 locked dependency pins match, and all 10 installed
checks pass with no failures or skips. The three function declarations retain
their executable bodies, arguments, annotations and decorators; their typing
reflection representation changes explicitly. No affected runtime consumer uses
that metadata. This preserves numerical behavior; hosted final-head security
qualification remains a separate gate.

The [report console repair](evidence/report-console-boundaries.json) constrains
acquisition logs to declared statuses/counts and registry logs to fixed registry
identities, groups, protocol statuses and booleans. Rich programmatic reports and
explicit output artifacts retain their detail. The registry console/--json schema
is intentionally narrowed and documented in CLI help. Twenty focused tests pass,
including real synthetic HTTP response sentinels and preservation of explicit
report detail. No scanner suppression or alternate output API is introduced.

### Repaired receiving candidate security replay

The [pinned full non-Rust replay](evidence/pinned-sast-replay.json) covers all
609 tracked supported sources with unchanged policy/rules: zero findings, scanner
errors, parser failures or missing targets. The two generic declarations files
use equivalent explicit TypeVars; a complete function AST comparison preserves
the executable bodies and callable bounds. Thirty-seven existing CLI, runtime
and source-scanner tests pass. The [Rust rule review](evidence/rust-pinned-rule-review.json)
finds no source for the three pinned environment-egress rules in any of the 75
tracked Rust files; fresh hosted engine execution is still required.

The complete staged change passes the unchanged Gitleaks policy with zero
detected findings. All 39 migration/continuity/docs guards, provider Ruff and
Conductor validation pass. The donor/receiving manifest now verifies 93 adapted
source files among the unchanged total of 1,733 imports plus seven additions.
The candidate preserves the accepted genomics container, Actions and font asset
updates through receiving main `8ecfa4658e073691532b7f0f88690f18571aee69`.
