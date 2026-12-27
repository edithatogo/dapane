# Protocol and evidence history

## Original local registration

The protocol and 24 literal cases were committed locally at
`b9485ef60799ed0a809d9c416c8b984065c7590e` before native comparison. They used
`benchmarks/static_v1/`. Main was pinned to
`e34f87c9df39a2132fecee142431cdeefb732471`.

The first comparison rejected all twelve contract violations and accepted all
seven controls and five source-truth defects. Two expected diagnostic codes were
wrong; 22/24 expectation checks passed. This failed original expectation check
is retained as an observation, not relabelled a passing run.

| Case | Original expected code | Observed and corrected code |
| --- | --- | --- |
| unsupported-discount | invalid_json | invalid_request |
| unsupported-rounding | unsupported_rounding | invalid_request |

Unknown typed fields and enum variants fail at typed deserialisation. They do
not reach the subsequent rounding validator. No evaluator or numerical expectation
changed to obtain these results.

## Local v1.1 acceptance

The correction and implementation were committed at
`5cc42f41d1713afab9348d781a38717d515b6b75`. The local suite passed **21 tests**,
including all 24 mutation expectations, all twelve cache scenarios at eight
requests, native failure/recovery, generated-segment replay, and 200 rational
half-even ties cross-checked with Decimal. This was one Linux/Python 3.12.14
execution with a Rust 1.99.1 locked offline CLI build.

## Environment loss and publication v1.2

Before paired timing collection, the environment became unavailable. The local
commits, binary and complete raw mutation artifact could no longer be accessed.
Their identities and tool-observed summaries survive in the conversation and
[local observations](evidence/local-observations.json); the local SHAs are not
claimed to be downloadable GitHub objects. Lost raw native outputs are not
fabricated or presented as a complete result bundle.

The implementation was reconstructed from the authored tool-call source.
The integrator's subsequently published ownership map reserves
`benchmarks/static/`, so publication uses that namespace and updates synthetic
source locators. This changes input/report identity. Protocol v1.2 records the
move, reconstruction and retained diagnostic corrections.

The publication revision includes the initially unexecuted build receipt,
paired runner, verifier and two extra gate tests. A small transport type guard
was added during static review. No new local execution was possible. The **exact
published head must be rebuilt, tested, linted and measured** before qualification.
Earlier 21-test evidence does not qualify this reconstructed source or its new
paths. There is no published timing or memory result.

No production files, expected shared fixtures, registry, credentials,
infrastructure, CI or security/release gates were changed. The draft PR and
track handoff retain the unresolved acceptance steps.

## Serde security runtime reception — v1.3

Registered on 2026-12-12 before new paired execution. The security update in
[PR #140](https://github.com/edithatogo/dapane/pull/140) produced runtime source
`b960432dac16427c8c96ecdd9c5b5f80171f47a6`. The existing static job correctly
[stopped at its runtime identity gate](https://github.com/edithatogo/dapane/actions/runs/48950001859/job/150554757727).
The prior pin was `b4bee6b482ead4fe936a89e5152c561af0d4396f`; the changed
runtime files are `Cargo.lock` and the three crate third-party notices. The
native evaluator and its numerical methods did not change.

Protocol v1.3 explicitly receives Serde 1.0.230 and serde_json 1.0.157. It retains
the same cases, literals, 8/32-request portfolios, twelve scenarios, warmup and
measurement counts, and acceptance rules. The mutation inventory changes only
its protocol identifier. The [previous registration](evidence/protocol-v1.2-before-serde-security-update.json)
is preserved byte-for-byte; earlier receipts and adverse/null observations remain
historical evidence. This runtime revision requires a fresh committed-source
build, tests, complete result bundle and verification. It does not relax the
runtime-file or clean-source guards or establish a performance claim.

The frozen v1.3 source `66792b686c2e9970d80779d0356da70c3ffacde5` subsequently
passed the unchanged standalone qualification command on Linux with CPython
3.15.2 and Rust 1.99.1: all sixteen checks, 32 tests without skips, 24 mutation
expectations and 24 paired comparisons. The independent verifier checked 144
pairs including warmups, 70 distinct request/report combinations and all 24
mutation cases. The runtime and clean-source guards passed before and after
execution. All twelve contract defects were rejected, all seven controls were
accepted, and none of the five source-truth defects was detected; that limitation
remains explicit. No positive speed effect was required or claimed.

The [dated receipt](evidence/protocol-v1.3-66792b6-qualification.json) binds source,
runtime, executable, lockfile and protocol hashes to the
[complete raw bundle](evidence/protocol-v1.3-66792b6-results.tar.gz). The archive
contains the original `results.json`, `inputs.json`, `reports.json` and
`checksums.json` bytes. Extract it into an unused directory and run
`python -m benchmarks.static.verify <directory>` to recheck the retained data.
The local result is not a hosted job or timing attestation, and later receiving
heads require fresh hosted checks. The frozen registration and older receipts
remain unchanged.

## MCHS migration runtime reception — v1.4

Registered on 2026-12-12 before new paired execution. The receiving merge source
`64088dcbfaf91a16a48becf811181be9010bdfbc` combines the MCHS migration with the
Serde dependency repair. Relative to v1.3's runtime pin
`b960432dac16427c8c96ecdd9c5b5f80171f47a6`, the unchanged runtime inventory differs
in exactly three paths: `crates/dapane-cli/NOTICE`, `crates/dapane-core/NOTICE`
and `crates/dapane-python/NOTICE`. Their added attribution preserves the imported
provider's separate licence and source-data terms. `Cargo.lock`, crate manifests,
the toolchain and native source are identical to the v1.3 runtime pin.

Protocol v1.4 records that receiving runtime explicitly. All 24 mutation cases,
literal numerical expectations, workloads, repetitions and acceptance conditions
remain unchanged; the mutation inventory changes only its protocol identifier.
The [v1.3 registration](evidence/protocol-v1.3-before-mchs-migration.json) is an
exact copy of the registration at
`66792b686c2e9970d80779d0356da70c3ffacde5`. Its
[receipt](evidence/protocol-v1.3-66792b6-qualification.json) and
[raw bundle](evidence/protocol-v1.3-66792b6-results.tar.gz), along with all older
receipts and adverse/null observations, remain unchanged.

At registration, fresh qualification of the committed source was pending.
The revision preserves the runtime-file and clean-source guards and requires a
native build, the complete test suite, fixed paired protocol and independent
bundle verification. The v1.3 result is not inherited by v1.4. No numerical method,
performance, empirical, clinical or release-readiness claim follows from this
notice-only runtime revision.

The frozen v1.4 source `1eb36b70515ec46a2841cf764bd0c67c58d4cf80` subsequently
passed the unchanged full static qualification on Linux with CPython 3.15.2 and
Rust 1.99.1. All sixteen checks passed, including 32 tests without skips, 24
mutation cases, 24 paired comparisons and clean-source checks before and after
execution. The independent verifier checked 144 pairs including warmups and 70
distinct request/report combinations. The executable SHA256 matches the prior
v1.3 build; the new receipt binds its fresh build to this source and runtime.

All twelve contract defects were rejected and all seven valid controls were
accepted. None of the five source-truth defects was detected. Timing samples,
nulls and slower observations remain in the original raw bundle; no speed
threshold or positive performance claim was introduced.

The [v1.4 receipt](evidence/protocol-v1.4-1eb36b7-qualification.json) identifies
the [complete raw bundle](evidence/protocol-v1.4-1eb36b7-results.tar.gz).
Extract its four unchanged JSON files into an unused directory and run
`python -m benchmarks.static.verify <directory>` to recheck the retained data.
The frozen registration and all prior receipts remain unchanged. This local
qualification does not substitute for the receiving head's hosted security,
privacy, provider or release checks.

## Integrated discount runtime — v1.5

Registered 2026-12-27 with runtime `a5cd70b4c04df1a07b285a89db9cfa77f32d77b7`
before collecting new timings. The [frozen v1.4 file](evidence/protocol-v1.4-before-discount-runtime.json)
has SHA-256 `b608728db5e1612e84fe29cef0e9fc521ca8b0cfac2b35039463824567caf856`.
The prior run and raw results retain their original source identities.

The new runtime adds the discount module, its public export and CLI route,
and Python interval and discount bindings. It updates the sha2 lock and
origin notices in the three crates. The case index changes only its protocol
identifier. All request fixtures and expected results are unchanged.
The protocol records a pending execution until the new source has its own
checks. It makes no speed, publication or empirical claim.
