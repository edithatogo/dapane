# Qodana OpenGrep supplement — 30 November 2026

This RQ-12 shared-change handoff is for Dapane's existing sole integrator under
the [ownership map](../parallel-ownership.md). Its three paths are the new advisory
workflow, this receipt and the index link. Track states, lane ownership and the
integration decision remain with their recorded owners.

## Source and execution identities

| Input | Exact identity |
| --- | --- |
| Dapane source base | `e0928ab4d5b68f953912679b95b4cb727c818b1b` |
| Dapane base tree | `c238c816afbcad5bac6748ce9fee4b4fab5591ac` |
| Requested upstream | `qodana/opengrep-sast-rules@ef50bd41b9200455901676fa816c9597e5b3b3a0` |
| Provider | `edithatogo/repository-standards@4057d1a05f862b62abba308c4eced9e0018ac180` |
| Provider tree | `6bc93ca223f780784f6b248a0194b41d5f40d415` |
| Complete bundle manifest SHA-256 | `9a3be44a7c0f48e6220784fcc303bcbe54e4cfbd1e55f7826676f7689298993b` |
| Standalone Linux x86 engine | OpenGrep `2.0.0`, 161,274,624 bytes |
| Engine SHA-256 | `37e93f4da5fd04a18c5c1febbdd12f7e98dfccd4d0c9cf2593bcb25eeb462da0` |
| Local interpreter | CPython `3.15.1`, repository `.venv` |
| Source inventory SHA-256 | `01487e0d7adcb714a1ad8507ea1e0f51f4896dbd08969618d038a9a261940e54` |
| Aggregate scan receipt SHA-256 | `c811b02cd571c788c320f7bb123a210115226dc42685ddc2bfc767efcbd307ff` |

Local execution used an archive of the provider tree verified against GitHub's
pinned commit. All 393 original rule records and the licence/notice inventory are
validated before profile selection. The provider's
[immutable notice](https://github.com/edithatogo/repository-standards/blob/4057d1a05f862b62abba308c4eced9e0018ac180/opengrep/qodana/NOTICE.md)
retains licence provenance; execution acquires the provider without vendoring
rules or installing Dapane application dependencies.

The source inventory is sorted `{path, sha256}` records, encoded as compact JSON
with sorted keys and a final newline. Source files are unchanged from the base.

## Observed local scan

`scan_qodana_profiles.py` ran from the repository root with the engine identity
above, `--source . --profiles auto`. It exited zero with empty outer stderr.

| Selected profile | Rules loaded | Tracked / scanned files | Advisory findings | Analysis errors |
| --- | ---: | ---: | ---: | ---: |
| Python | 68 | 315 / 315 | 153 | 0 |
| JavaScript/TypeScript | 114 | 2 / 2 | 1 | 0 |
| C/C++ | 62 | 3 / 3 | 3 | 0 |
| Total | 244 | 320 / 320 | 157 | 0 |

Targets comprise 314 `.py`, one `.pyi`, two `.js`, two `.c` and one `.h` file.
All profiles completed. Six exact version-bound option notices were accepted,
two per profile. Other diagnostics, skipped targets and incomplete rule/target
receipts remain failures.

C#, Go, Java, Scala and Swift have no tracked targets. The bundle has no Rust
profile, so its coverage excludes Dapane's 39 tracked Rust files. JavaScript has
114 rule declarations and 40 explicit TypeScript declarations. These counts do
not establish per-rule semantic detection coverage or historical registry parity.

The disclosed temporary `python-wildcard-call-selector` normalization binds
`python_exec_rule-linux-command-wildcard-injection` from original SHA-256
`c78b58400f82dfb4b16f6d84549d0a587fc7ee00323159fdbee87e7991deb045`
to derived SHA-256
`1af468e26295af00a2d736207de6550d972f9c031471832772e67cc713f71b5e`.
Original upstream bytes and all 68 IDs are retained; the scoped selector moves
into the `os` branch, preserving the subprocess alternative, filter and exclusion.

The 157 advisories need separate review. Raw reports are deleted; only aggregate
counts are emitted. This is not evidence of vulnerability absence.

## Workflow and retained gates

The [workflow](../../.github/workflows/opengrep-qodana.yml) runs on PRs, main pushes
and manual dispatch with read-only contents permission, a bounded Linux job and
existing runner-hardening/runtime actions. It refuses an existing or symlinked
`.venv`, creates the verified CPython 3.15.1 environment, and verifies engine size,
digest and version. Scanner telemetry is disabled.

Existing offline security, privacy, hooks, release, numerical and installed-artifact
gates retain their acceptance criteria. The local router selects Conductor checks
for these paths; actual OpenGrep execution is the separate scan recorded above.

The three paths are disjoint from the eight open PRs observed at the base,
including PR #77's shared records and PR #34's hook configuration. This draft
requires the existing integrator's review and merge decision.

## Validation and handoff

Observed local checks passed:

- Actionlint `1.7.12` for the new workflow.
- Ordinary staged local CI: Gitleaks, Conductor validation (17 tracks, 12
  requirements, 205 tasks), and all 12 Conductor regression tests.

```sh
git config --local core.hooksPath .githooks
.venv/bin/python scripts/run_local_ci.py --staged --runner auto --profile
```

The normal pre-push hook scans the actual outgoing commit range and runs selected
local CI. Native parity is its documented fallback without `act`/Docker. Final
commit identities and hook results accompany the candidate handoff.

Hosted execution remains pending at this handoff. Local qualification establishes
neither GitHub acceptance nor numerical or release readiness.
