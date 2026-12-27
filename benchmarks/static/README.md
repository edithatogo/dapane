# Independent static synthetic benchmarks

This is the bounded F1/F2.1–2 implementation for
[the existing benchmark track](../../conductor/tracks/frontier_benchmarks_20261108/index.md).

**Current registration** [Protocol v1.5](PROTOCOL.md) pins the integrated runtime
at `a5cd70b4c04df1a07b285a89db9cfa77f32d77b7`. It retains all 24 cases and
the independent correctness checks. New execution is required because the CLI,
kernel and Python bindings changed. These fixtures cover static requests only.
They do not evaluate the new discount API. The [v1.4 registration](evidence/protocol-v1.4-before-discount-runtime.json)
and its results remain available for comparison.

**Previous v1.4 execution** [Protocol v1.4](PROTOCOL.md) receives the MCHS migration
attribution notices at merged runtime
`64088dcbfaf91a16a48becf811181be9010bdfbc`. Only the three crate `NOTICE` files
differ from the v1.3 runtime pin. The lockfile, manifests, toolchain, Rust source,
numerical methods and all fixed expectations remain unchanged. Fresh local
qualification at `1eb36b70515ec46a2841cf764bd0c67c58d4cf80` passed all sixteen
checks, 32 tests without skips, 24 mutation cases and 24 paired comparisons.
The [v1.4 receipt](evidence/protocol-v1.4-1eb36b7-qualification.json) binds that
source and runtime to the [complete raw bundle](evidence/protocol-v1.4-1eb36b7-results.tar.gz).
Independent verification checked 144 pairs and 70 distinct request/report
combinations. A receiving head still requires fresh hosted checks.
[History](HISTORY.md#mchs-migration-runtime-reception--v14) records the reviewed
boundary and preserves the previous registration byte-for-byte.

**Previous v1.3 execution:** source
`66792b686c2e9970d80779d0356da70c3ffacde5` passed all sixteen
qualification checks, 32 tests, 24 mutation cases and 24 paired comparisons.
The [receipt](evidence/protocol-v1.3-66792b6-qualification.json) identifies the
[complete raw protocol bundle](evidence/protocol-v1.3-66792b6-results.tar.gz),
including 144 verified pairs and 70 distinct request/report checks. A receiving
head still requires its own hosted checks. The
[v1.3 history](HISTORY.md#serde-security-runtime-reception--v13) records the Serde
security reception and preserves the earlier protocol and receipts.

**Historical formatting source:** `7137bb5e87b7e79e8c780e9c0576434606072065` passed
local and hosted 23-test acceptance, the offline native build, fixed protocol and
bundle verification. See the
[dated quality follow-up](../../conductor/tracks/frontier_benchmarks_20261108/quality-followup-20261115.md)
for source identities, independent computational review, null/slower results and
remaining holds. The final documentation head is qualified separately in PR #24.

**Historical initial published state: draft, exact-head execution blocked.** An earlier local
counterpart passed 21 tests, including the 24 mutation cases and complete-report
comparisons for 12 update scenarios. The execution environment then became
unavailable. The published source was reconstructed from the authored code and
moved to the integrator's reserved `benchmarks/static/` namespace. Those earlier
tests do **not** qualify this exact published revision. The build-receipt, timing
runner, offline bundle verifier and two additional gate tests were then unexecuted.
That initial state is retained as history; the later source-specific receipt above
records their actual execution.

See [protocol](PROTOCOL.md), [comparators](COMPARATORS.md),
[protocol history and corrections](HISTORY.md), and
[retained local observations](evidence/local-observations.json).

## What this implements

- Twenty-four invented point/interval cases: seven controls, twelve contract
  defects and five defects requiring source truth that the evaluator lacks.
- A separate Fraction-based arithmetic oracle plus authored literal expectations.
- Experimental caching of **complete independent requests**. Every changed request
  still goes through the unchanged Rust CLI. Complete reports, including digests,
  must match full recomputation byte for byte.
- Transactional cache updates, executable and full-input identity, failed-request
  rejection, eviction, immutable output bytes and conservative invalidation.
- A fixed paired-measurement protocol with fresh seeding per pair and honest null,
  equal or slower observations. Source-specific descriptive results are retained
  with their measured boundaries and do not establish a general speed advantage.
- A result-bundle writer/verifier that retains raw inputs/reports, source/binary
  identities, raw timing pairs, measured boundaries and explicit unmeasured fields.

This is test tooling, not a Dapane production API. It adds no runtime dependency
and changes no evaluator, schema, installed wrapper, manifest, lockfile or CI.

## Reproduce the exact source

From a clean checkout of the exact PR head, with Rust 1.99.1 and Python 3.12+
available, use a writable directory outside the checkout for evidence. The
existing locked Cargo dependency cache must be populated; the build stays offline.

```sh
python3 -m benchmarks.static.build \
  --target-dir /tmp/dapane-static-target \
  --receipt /tmp/dapane-static-build.json

DAPANE_BENCH_CLI=/tmp/dapane-static-target/release/dapane \
  python3 -m unittest discover -s benchmarks/static/tests -v

ruff check benchmarks/static
ruff format --check benchmarks/static

python3 -m benchmarks.static.run \
  --cli /tmp/dapane-static-target/release/dapane \
  --build-receipt /tmp/dapane-static-build.json \
  --output /tmp/dapane-static-result

python3 -m benchmarks.static.verify /tmp/dapane-static-result
```

Use unused receipt/output paths: existing evidence is never overwritten.
The native tests require `DAPANE_BENCH_CLI`; an unavailable executable is a
failure, not a skipped acceptance suite. The runner requires a clean source tree,
checks the pinned runtime files against the protocol baseline and binds the
receipt to the exact executable. Changed runtime sources need a reviewed protocol
revision rather than relabelling older evidence.

A normal run writes `results.json`, `inputs.json`, `reports.json` and
`checksums.json`. A failed experiment retains its observations with a failed
status and no timing summary for the failing comparison. A checksum verifies
identity, not authorship or the accuracy of a source assertion.

The integrator has connected this namespace to explicit standalone qualification
and reconciled the track registry. The
[handoff](../../conductor/tracks/frontier_benchmarks_20261108/HANDOFF.md)
records artifact retention and remaining integration/security holds. Offline
security remains queued, not passed; PR #20 privacy findings remain independent.
No gate is waived and no frontier, empirical, clinical, cross-platform or
release-readiness claim is made. The frozen protocol's publication-status text
describes its original registration state; later qualification is recorded in
separate exact-source receipts without altering that protocol.

## Native pathway and decision experiments

The [results](evidence/native-experiments.json) identify the runtime and the digest of the [full compressed JSON bundle](evidence/native-experiments.json.gz). The installed provider environment uses the revisions in the decision track. Run from the repository root with paths to the qualified native executables and wheel.

```sh
python -m benchmarks.static.native_experiments --cli "$DAPANE_CLI" --process-cli "$DAPANE_PROCESS_CLI" --fiscal "$DAPANE_FISCAL_BIN" --innovate "$DAPANE_INNOVATE_BIN" --wheel "$DAPANE_VOIAGE_WHEEL" --out "$output"
```
