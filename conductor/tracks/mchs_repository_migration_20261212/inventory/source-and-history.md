# MCHS source scope and history recovery

Observation date: **12 December 2026**. Donor commit `269d6441bcf45d516cf7c76e12066ce068f6900f`; donor tree `4f3ceb12a01a1447cda31d84f7dfa16167d97152`.

## Source composition and exclusions

The complete donor tree has **7,764 regular files** occupying **1,249,400,661 bytes**, plus one Conductor gitlink. `archive/` accounts for 6,019 files and 1,239,253,468 bytes. The remaining non-archive source is 10,147,193 bytes before the other explicit exclusions. The [size inventory](source-size-inventory.json) records each source root and archive extension.

| Path/group | Receiving disposition | Reason and retained record |
| --- | --- | --- |
| Maintained source, contracts, tests, wrappers, docs and notices | Import beneath `providers/mchs/` | Preserve domain/API identities and scoped source qualifications. File-level identity and receiving changes belong to the [source manifest](../source-manifest.json). |
| `archive/**`; `excel_calculator/archive/**` | Exclude raw artifacts from ordinary receiving Git; preserve source identities and restore scope | Existing [ADR 0001](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/docs/adr/0001-source-archive-storage.md) and [archive policy](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/conductor/source-archive.md) select externally stored raw artifacts with checksum-verified restoration. |
| `dist/**` | Exclude generated donor distribution output | Preserve published release identities and separately verify historical artifact recovery. |
| Conductor gitlink and root submodule activation metadata | Preserve identity in inventory; do not activate nested donor submodule configuration | Submodule object `6e8f9a860bcdd6a2c423473c12e745200688c633` originates from `https://github.com/gemini-cli-extensions/conductor.git`. A donor bundle does not include the separate submodule object database. |
| `.DS_Store` files | Omit workstation metadata | No calculator/runtime function; original identities remain in the source-path inventory. |
| `power-platform/evidence/screenshots/**` | Exclude operational screenshots from public receiving source | Eight files include authenticated tenant/account and service-topology observations. Retain hashes and private donor recovery; do not republish them as demonstration fixtures. |
| Populated operational evidence text, associated capture code and tests | Consistent sanitisation of observed live identifiers; explicitly historical and non-deployable | [Review manifest](operational-evidence-review.json) records 35 affected text paths. Valid synthetic UUID shape does not identify a working tenant or app. Preserve original SHA-256 and disclose modifications. |
| Two `tests/fixtures/bundles/acute_2025/*.parquet` files | Retain | Existing synthetic fixtures support calculation/format verification. |
| Small MATLAB/Stata ZIPs and Smithery `.mcpb` | Retain as historical source package evidence | Archive inspection found source/text contents, not bundled native runtimes. Preserve licence, SHA-256 and historical release status; no new package release qualification follows. |

## Source rights and calculator restoration

The donor [2026 manifest](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/reference-data/2026/manifest.yaml) explicitly records that an artifact-specific licence is not separately stated for the IHACPA source packages. Public accessibility does not by itself establish new redistribution rights. Existing root/Julia notices and Rust manifest licence declarations must remain visible; native redistribution qualification continues under [source issue #432](https://github.com/edithatogo/mchs/issues/432).

For any needed raw artifact, record the approved storage/source URI, original URL and release identity, byte size and SHA-256; fetch from that approved source; verify the checksum before extraction; then execute a selected calculator fixture using the restored files. An absent or HTML-only acquisition remains an explicit gap. Do not claim restoration from a manifest alone.

`nwau_py.utils.sas_ref_dir()` resolves reference packages under `archive/sas` relative to the working directory. Imported unit tests can use retained synthetic/reference fixtures and explicit parameter paths, but that does not prove that an arbitrary historical year works with no restored official tables. The original Python source distribution already prunes `archive/`; installation and official-data restoration are separate checks.

## Branch and tag inventory

The full source clone contains 17 branch heads (master plus 16 topic branches), six tags and the default-branch alias. [Machine-readable history inventory](refs-and-history.json) retains full object, peeled commit and tree SHAs, plus **every commit ID not reachable from master** for each ref. Ahead counts are a graph observation: squash merges mean they cannot be interpreted as unimplemented functionality.

| Source ref | Observed commit | Commits not reachable from pinned master |
| --- | --- | ---: |
| `refs/heads/chore/GHA-161256-stepsecurity-remediation` | [`d3c2844b64ed`](https://github.com/edithatogo/mchs/commit/d3c2844b64ed836274ff8b6b7038e9b503781c5c) | 1 |
| `refs/heads/codex/address-registry-blockers` | [`2f6a9928f5af`](https://github.com/edithatogo/mchs/commit/2f6a9928f5af6a4f6d419e6063e0090a1969149a) | 5 |
| `refs/heads/codex/archive-reviewed-tracks-20260625` | [`4b7717bb9f7d`](https://github.com/edithatogo/mchs/commit/4b7717bb9f7dc5e508e88704333510d45fb2773d) | 112 |
| `refs/heads/codex/ihacpa-coverage-tracks-20260703` | [`5c62bc5154ca`](https://github.com/edithatogo/mchs/commit/5c62bc5154ca22c855ad94c54d6f1b4187e6357b) | 14 |
| `refs/heads/codex/local-cleanup-backup-20260624-031548` | [`9740389d4788`](https://github.com/edithatogo/mchs/commit/9740389d47880ba9632fb5a7b8b4ea1f68a82e75) | 6 |
| `refs/heads/codex/mcp-registry-publication` | [`444a8c439d52`](https://github.com/edithatogo/mchs/commit/444a8c439d524f1faf2b8eb58db747a19ee6a3f3) | 2 |
| `refs/heads/codex/registry-gate-publication-evidence-20260617` | [`bac6c8b6025c`](https://github.com/edithatogo/mchs/commit/bac6c8b6025c5add79f7bbab585f7205336af214) | 220 |
| `refs/heads/codex/rust-cli-core-migration` | [`9e12f22d5206`](https://github.com/edithatogo/mchs/commit/9e12f22d52065d28b9099d4a244090f782ad6695) | 38 |
| `refs/heads/codex/rust-cli-mcp-promotion-evidence` | [`6bc57f9a2a22`](https://github.com/edithatogo/mchs/commit/6bc57f9a2a2242f6ab96bfd26e9f04086909894a) | 42 |
| `refs/heads/codex/rust-mcp-core-migration` | [`1486f55cbc22`](https://github.com/edithatogo/mchs/commit/1486f55cbc22474868d807433667c15f8b7619b3) | 40 |
| `refs/heads/codex/rust-migration-track-hardening` | [`2140d8245000`](https://github.com/edithatogo/mchs/commit/2140d8245000e7a9a009eec5bd7ea4a4ec8f2ec6) | 36 |
| `refs/heads/dependabot/npm_and_yarn/docs-site/nanoid-3.3.18` | [`c56576d64756`](https://github.com/edithatogo/mchs/commit/c56576d64756e10f1b781e468800e87502a4ad98) | 1 |
| `refs/heads/dependabot/uv/certifi-2026.10.19` | [`b91ada2baf17`](https://github.com/edithatogo/mchs/commit/b91ada2baf173fea49955cd6e7a944e48e21c344) | 1 |
| `refs/heads/dependabot/uv/urllib3-2.8.0` | [`315c65e5ba2a`](https://github.com/edithatogo/mchs/commit/315c65e5ba2afbbff1367a328d439202bf72a761) | 1 |
| `refs/heads/master` | [`269d6441bcf4`](https://github.com/edithatogo/mchs/commit/269d6441bcf45d516cf7c76e12066ce068f6900f) | 0 |
| `refs/heads/quality-gates-registry-coverage-20260612` | [`9740389d4788`](https://github.com/edithatogo/mchs/commit/9740389d47880ba9632fb5a7b8b4ea1f68a82e75) | 6 |
| `refs/heads/security/offline-ai-security-rollout-20261111` | [`fea1df638391`](https://github.com/edithatogo/mchs/commit/fea1df638391ab2cc12092dcb936ed1a7bd73d22) | 1 |
| `refs/tags/bindings/go/v0.1.0` | [`48a658adeb88`](https://github.com/edithatogo/mchs/commit/48a658adeb882033147b1fdd4c6b9c0eafcdf727) | 0 |
| `refs/tags/language-interop-v0.1.0` | [`c500b8ab8609`](https://github.com/edithatogo/mchs/commit/c500b8ab860917b125bbf07f030b0dd36e46fd61) | 0 |
| `refs/tags/nwau-c-abi-v0.1.0` | [`7bdc452328f9`](https://github.com/edithatogo/mchs/commit/7bdc452328f9a4491183b4d7160df270f2fd7fe1) | 0 |
| `refs/tags/v0.2.0` | [`39087afa7648`](https://github.com/edithatogo/mchs/commit/39087afa7648a29abbaeaec6a229ba412ab5e077) | 0 |
| `refs/tags/v0.2.1` | [`131ac20de4ce`](https://github.com/edithatogo/mchs/commit/131ac20de4ce608febf0a6653499babfe5c072c2) | 0 |
| `refs/tags/v0.2.2` | [`ff72bdb4b435`](https://github.com/edithatogo/mchs/commit/ff72bdb4b435734c88eafb9f2c2c1caf432291f4) | 0 |

Keep all refs without rewriting or deleting them. In particular, local-cleanup backup and registry-evidence branches remain provenance records. Compare each proposed implementation change against squash-merged master before moving additional code; never merge a long historical branch solely because it is ahead by commit count.

## Recovery acceptance still to execute

The observed full clone and these JSON files are not durable backup evidence. Before retirement, the integrator must:

1. Capture final branch/tag heads after the migration handoff and retain all Git objects in an approved durable mirror or bundle. Preserve its SHA-256 and access policy. Avoid importing the full raw-binary history into public Dapane without the relevant source/storage determination.
2. Restore that mirror or bundle into a new isolated repository, run Git integrity checks, and compare every expected ref, peeled commit and tree against this inventory. Retrieve separate submodule objects if their recovery is required. Record the exact commands, hashes and results.
3. Preserve needed GitHub-native history separately: issues/comments, pull requests/reviews, release descriptions/assets and relevant workflow receipts are not contained in a Git bundle. Current open-work snapshots here cover 36 issues/24 comments; all historical discussion has not been exported.
4. Mirror supported historical distribution assets byte-for-byte, verify metadata digests, and exercise a fresh supported consumer against successor URLs without MCHS access. Asset metadata and current checkout files do not prove a successful release download.
5. Recheck donor changes and reconcile active publishing, documentation and module consumers. Record archive and privacy decisions separately. A private archived donor preserves authorised owner recovery but makes no public compatibility or provenance URL guarantee.

No remote ref, issue, release, repository setting, registry identity or tenant configuration was changed by this audit. `ready_to_archive` and `ready_to_make_private` remain false in its receipt until the receiving migration track supplies the missing evidence.
