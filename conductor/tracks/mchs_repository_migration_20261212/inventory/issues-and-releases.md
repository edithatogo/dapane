# MCHS open work, releases and public dependencies

Observation date: **12 December 2026**. Donor commit: [`269d6441bcf45d516cf7c76e12066ce068f6900f`](https://github.com/edithatogo/mchs/commit/269d6441bcf45d516cf7c76e12066ce068f6900f).

**Ready to archive: false. Ready to make private: false.** These inventory records preserve work and source identities; they do not transfer GitHub issues, mirror release assets, change registry publishers or demonstrate independent recovery.

## Evidence and privacy boundary

The live GitHub inventory found 36 open issues, no open pull requests, five published releases, one draft release and 16 published release assets. [Source snapshots](source-audit.json) preserve issue/release bodies and [comment snapshots](open-issue-comments.json) preserve all 24 comments on the 10 open issues with discussion. The remaining 26 open issues had no comments at observation.

Concrete authenticated tenant, account and app identifiers in one issue body and five comments have been replaced by explicitly synthetic or non-deployable values. Every original body has a SHA-256 identity, and its original public GitHub URL is retained. The private replacement map is deliberately absent. The redacted records preserve technical scope and acceptance conditions; they are historical evidence and must not be used as deployment configuration.

## Open work carried into Dapane

All rows remain **open scope preserved in this inventory**. Dapane issue URLs are currently null: no transfer, closure or new issue posting is claimed. The roles below assign continued scope to the existing MCHS domain and publication owners within Dapane; they do not invent new named maintainers. The migration integrator must either link each row to a destination issue or explicitly accept its continuing work in the receiving Conductor backlog before retirement.

| Source issue | Title | Category | Ongoing ownership |
| --- | --- | --- | --- |
| [#432](https://github.com/edithatogo/mchs/issues/432) | Qualify Julia native binary redistribution rights and release notices | Native rights and release notices | MCHS native release and component licence owner; `providers/mchs/rust/` |
| [#424](https://github.com/edithatogo/mchs/issues/424) | Qualify Parquet encrypted Bloom-filter exposure and RustSec dependency findings | Rust dependency assurance | MCHS dependency/security owner and Dapane CI integrator; `providers/mchs/rust/` |
| [#396](https://github.com/edithatogo/mchs/issues/396) | Reconcile current-year costing, runtime and repository backlog | Current-year/runtime backlog | MCHS calculator/source owner; `providers/mchs/conductor/` |
| [#376](https://github.com/edithatogo/mchs/issues/376) | Dependency update dashboard | Dependency automation | Dapane maintenance integrator; supersede donor bot dashboard only after receiver coverage; `providers/mchs/` |
| [#373](https://github.com/edithatogo/mchs/issues/373) | Testing: adopt bounded test-acceleration profiles | Bounded testing | MCHS test owner and Dapane CI integrator; `providers/mchs/tests/` |
| [#368](https://github.com/edithatogo/mchs/issues/368) | [Quality frontier] Complete evidence-based repository hardening | Repository assurance | Dapane assurance integrator with MCHS acceptance criteria; `providers/mchs/conductor/` |
| [#367](https://github.com/edithatogo/mchs/issues/367) | [Quality frontier] Maximise security and solo-maintainer context | Security and maintainer context | Dapane security integrator with MCHS source evidence; `providers/mchs/conductor/` |
| [#366](https://github.com/edithatogo/mchs/issues/366) | [Quality frontier] Close warranted testing and CI/CD gaps | Testing and CI | Dapane CI integrator with MCHS runtime owners; `providers/mchs/tests/` |
| [#359](https://github.com/edithatogo/mchs/issues/359) | Registry: prepare JOSS submission readiness | Research software publication | MCHS scholarly/publication owner; `providers/mchs/conductor/` |
| [#358](https://github.com/edithatogo/mchs/issues/358) | Registry: assess RRID eligibility and evidence | Research identifier eligibility | MCHS scholarly/publication owner; `providers/mchs/conductor/` |
| [#357](https://github.com/edithatogo/mchs/issues/357) | Registry: archive releases with Software Heritage | Public source preservation | Migration integrator and scholarly/publication owner; `providers/mchs/conductor/` |
| [#356](https://github.com/edithatogo/mchs/issues/356) | track: Research software registry readiness | Research registry coordination | MCHS scholarly/publication owner; `providers/mchs/conductor/` |
| [#355](https://github.com/edithatogo/mchs/issues/355) | Track: Adopt shared code-scanning gate | Shared security scan | Dapane security/CI integrator; `providers/mchs/.github/` |
| [#354](https://github.com/edithatogo/mchs/issues/354) | bug: reconcile branch workflow files with current GitHub Actions hardening | Workflow hardening | Dapane CI integrator; donor workflow history remains inert; `providers/mchs/.github/` |
| [#353](https://github.com/edithatogo/mchs/issues/353) | feat: add worked-example scenario and sensitivity report | Worked-example sensitivity | MCHS worked-example owner; `providers/mchs/examples/` |
| [#352](https://github.com/edithatogo/mchs/issues/352) | feat: add public dataset disclosure-risk and safe-output policy | Dataset disclosure and outputs | MCHS dataset governance owner; `providers/mchs/contracts/` |
| [#351](https://github.com/edithatogo/mchs/issues/351) | feat: add worked-example surface conformance harness | Worked-example conformance | MCHS worked-example and test owner; `providers/mchs/tests/` |
| [#350](https://github.com/edithatogo/mchs/issues/350) | feat: add reusable public dataset provenance and data-quality report contract | Dataset provenance/quality | MCHS source/provenance owner; `providers/mchs/contracts/` |
| [#349](https://github.com/edithatogo/mchs/issues/349) | feat: add public dataset downloader and cache guard | Dataset download/cache | MCHS acquisition owner; `providers/mchs/scripts/` |
| [#348](https://github.com/edithatogo/mchs/issues/348) | feat: add public dataset suitability registry | Dataset suitability | MCHS source/provenance owner; `providers/mchs/contracts/` |
| [#347](https://github.com/edithatogo/mchs/issues/347) | feat: add FHIR and MEDS public dataset interop worked examples | FHIR/MEDS examples | MCHS worked-example and interoperability owner; `providers/mchs/examples/` |
| [#346](https://github.com/edithatogo/mchs/issues/346) | feat: add MIMIC-IV-ED public dataset worked example | MIMIC-IV-ED example | MCHS worked-example owner; retain dataset-access restrictions; `providers/mchs/examples/` |
| [#333](https://github.com/edithatogo/mchs/issues/333) | track: Repo Health 9 9 Power Platform Completion 20260521 | Power Platform programme | MCHS optional Power Platform owner; no inherited tenant deployment; `providers/mchs/power-platform/` |
| [#304](https://github.com/edithatogo/mchs/issues/304) | track: conda-forge Feedstock Submission | Conda publication | MCHS package/publication owner; external maintainer review remains external; `providers/mchs/conda/` |
| [#299](https://github.com/edithatogo/mchs/issues/299) | track: R CRAN Registry Submission | R publication | MCHS R/package owner; external CRAN acceptance remains external; `providers/mchs/r-binding/` |
| [#267](https://github.com/edithatogo/mchs/issues/267) | track: Power Platform Operational Evidence | Power Platform operational evidence | MCHS optional Power Platform owner; preserve redacted historical records; `providers/mchs/power-platform/` |
| [#209](https://github.com/edithatogo/mchs/issues/209) | chore: automate IHACPA source and license audit with track and issue drafting | Source/licence discovery | MCHS source-acquisition owner; `providers/mchs/scripts/` |
| [#208](https://github.com/edithatogo/mchs/issues/208) | feat: add optional ONNX export and parity validation for formula IR | Formula IR export/parity | MCHS formula/IR owner; no duplicate Dapane valuation kernel; `providers/mchs/rust/` |
| [#207](https://github.com/edithatogo/mchs/issues/207) | feat: add JSON AST formula IR for calculator formulas | Formula IR | MCHS formula/IR owner; `providers/mchs/rust/` |
| [#206](https://github.com/edithatogo/mchs/issues/206) | feat: support pluggable AR-DRG grouper providers without redistributing proprietary logic | Licensed grouper providers | MCHS classification/provider owner; `providers/mchs/nwau_py/` |
| [#205](https://github.com/edithatogo/mchs/issues/205) | feat: enrich public classification mapping metadata and local mapping hooks | Classification mappings | MCHS classification/source owner; `providers/mchs/nwau_py/` |
| [#204](https://github.com/edithatogo/mchs/issues/204) | feat: add local-only licensed asset registry and restricted-asset guards | Restricted-asset guards | MCHS licensed-source governance owner; `providers/mchs/nwau_py/` |
| [#203](https://github.com/edithatogo/mchs/issues/203) | feat: publish generated calculator capability matrix and runtime support status | Capability/support matrix | MCHS validation/publication owner; `providers/mchs/contracts/` |
| [#202](https://github.com/edithatogo/mchs/issues/202) | feat: incorporate redistributable IHACPA calculator surfaces by year and stream | Calculator source parity | MCHS calculator/source owner; preserve stream/year-scoped qualification; `providers/mchs/nwau_py/` |
| [#201](https://github.com/edithatogo/mchs/issues/201) | bug: single-source IHACPA pricing constants and correct NEP25 | Pricing constants/source consolidation | MCHS calculator/source owner; completed subchanges do not close remaining scope; `providers/mchs/nwau_py/` |
| [#150](https://github.com/edithatogo/mchs/issues/150) | [Power Platform blocker] service URL and API key required for connector connection | Power Platform connection blocker | MCHS optional Power Platform operator/owner; requires real future configuration; `providers/mchs/power-platform/` |

Open native-rights issue **#432** and dependency issue **#424** retain their original acceptance conditions. Root/Julia MIT notices and the pre-existing Apache-2.0 declarations in Rust manifests are preserved; the import does not determine new licensing rights or authorise native redistribution. Older issue wording may predate subsequent dependency changes; a source move is not evidence that those residual acceptance criteria passed.

## GitHub releases and assets

The initial inventory captured GitHub asset metadata. The subsequent [local recovery receipt](release-recovery.json) verifies **all 16 published assets, totalling 879,934 bytes**, downloaded from their original release URLs: every byte count and SHA-256 matches the recorded metadata. All five targets covered by the published checksum text files also pass; the C-ABI source archives additionally match their SHA-512 values. Archive inspection found UTF-8 software/source and package metadata, with no native executables, images, unsafe member paths or matches for the operational identifiers reviewed during migration. This is bounded content inspection, not complete security or rights clearance.

The verified bytes remain in transient local scratch. **No public successor hosting, durable backup, package installation or redistribution acceptance is claimed.** The initial snapshot retains its original observation state; the recovery receipt is the later evidence. Preserve exact bytes: a rebuilt package with the same filename is not a recovered historical release.

| Release | Observed state | Published assets |
| --- | --- | --- |
| [v0.2.3](https://github.com/edithatogo/mchs/releases/tag/untagged-21d3dab5644a3ca330b0) | Draft; not published | 0 |
| [nwau-c-abi-v0.1.0](https://github.com/edithatogo/mchs/releases/tag/nwau-c-abi-v0.1.0) | Published 2026-05-25T15:04:58Z | 4 |
| [language-interop-v0.1.0](https://github.com/edithatogo/mchs/releases/tag/language-interop-v0.1.0) | Published 2026-05-25T15:32:45Z | 2 |
| [v0.2.2](https://github.com/edithatogo/mchs/releases/tag/v0.2.2) | Published 2026-05-17T04:44:25Z | 4 |
| [v0.2.1](https://github.com/edithatogo/mchs/releases/tag/v0.2.1) | Published 2026-05-12T09:12:29Z | 3 |
| [v0.2.0](https://github.com/edithatogo/mchs/releases/tag/v0.2.0) | Published 2026-05-12T08:15:01Z | 3 |

| Release | Asset | Bytes | Reported and locally verified SHA-256 |
| --- | --- | ---: | --- |
| `nwau-c-abi-v0.1.0` | [nwau-c-abi-0.1.0-source-r2.checksums.txt](https://github.com/edithatogo/mchs/releases/download/nwau-c-abi-v0.1.0/nwau-c-abi-0.1.0-source-r2.checksums.txt) | 253 | `743c11ed8bf8b2a0eb0ef9cd65094007b921d47e8626f6c1254c856538ed66a4` |
| `nwau-c-abi-v0.1.0` | [nwau-c-abi-0.1.0-source-r2.tar.gz](https://github.com/edithatogo/mchs/releases/download/nwau-c-abi-v0.1.0/nwau-c-abi-0.1.0-source-r2.tar.gz) | 9,328 | `e42c7948828a7ea8b581782817a342db577588d9398ba683b34c45ca49ef2bf1` |
| `nwau-c-abi-v0.1.0` | [nwau-c-abi-0.1.0-source.checksums.txt](https://github.com/edithatogo/mchs/releases/download/nwau-c-abi-v0.1.0/nwau-c-abi-0.1.0-source.checksums.txt) | 250 | `2ede12e60c0741354c10d69e33a40b929ffa3227114c056462eedb17f0871dd0` |
| `nwau-c-abi-v0.1.0` | [nwau-c-abi-0.1.0-source.tar.gz](https://github.com/edithatogo/mchs/releases/download/nwau-c-abi-v0.1.0/nwau-c-abi-0.1.0-source.tar.gz) | 9,328 | `e42c7948828a7ea8b581782817a342db577588d9398ba683b34c45ca49ef2bf1` |
| `language-interop-v0.1.0` | [mchs-matlab-interop-0.1.0.zip](https://github.com/edithatogo/mchs/releases/download/language-interop-v0.1.0/mchs-matlab-interop-0.1.0.zip) | 8,114 | `7e4b0e628fa72b7f21f133e89d321d64291a8e4c087e34c207c7040610765f3c` |
| `language-interop-v0.1.0` | [mchs-stata-interop-0.1.0.zip](https://github.com/edithatogo/mchs/releases/download/language-interop-v0.1.0/mchs-stata-interop-0.1.0.zip) | 2,371 | `ba2bb2b43b92c8eda0b20ee7f7de888e69be8e2a0abd3480100db6a216ec6bb2` |
| `v0.2.2` | [checksums.txt](https://github.com/edithatogo/mchs/releases/download/v0.2.2/checksums.txt) | 279 | `3cdc3e140442eb552cf738017fbeee415a52347182123c85317b57aa83cf09ca` |
| `v0.2.2` | [nwau_py-0.2.2-py3-none-any.whl](https://github.com/edithatogo/mchs/releases/download/v0.2.2/nwau_py-0.2.2-py3-none-any.whl) | 178,346 | `3b2567e25550d84104530247d89cf65247afc7bf6138f8321d5bcd2ed48c0228` |
| `v0.2.2` | [nwau_py-0.2.2.tar.gz](https://github.com/edithatogo/mchs/releases/download/v0.2.2/nwau_py-0.2.2.tar.gz) | 150,282 | `8fda1fbf6f889ff64f180542ed4a203208b452838052ab92645c4146bc2c9ae1` |
| `v0.2.2` | [sbom.cdx.json](https://github.com/edithatogo/mchs/releases/download/v0.2.2/sbom.cdx.json) | 192 | `41fedca94c0e7cdb0865c7806ebddf4cf7f2b682c874e23d1f5a24fbc575eb7f` |
| `v0.2.1` | [default.gitignore](https://github.com/edithatogo/mchs/releases/download/v0.2.1/default.gitignore) | 1 | `684888c0ebb17f374298b65ee2807526c066094c701bcc7ebbe1c1095f494fc1` |
| `v0.2.1` | [nwau_py-0.2.1-py3-none-any.whl](https://github.com/edithatogo/mchs/releases/download/v0.2.1/nwau_py-0.2.1-py3-none-any.whl) | 149,832 | `9f1eaf45ef77452f25c133fe681b55d651b0558983b3270e7d6ab7db78099e7a` |
| `v0.2.1` | [nwau_py-0.2.1.tar.gz](https://github.com/edithatogo/mchs/releases/download/v0.2.1/nwau_py-0.2.1.tar.gz) | 110,869 | `6ae056d188a59d668481e225649ffb954f7180cbff5ce1255d02bc6dcbd63790` |
| `v0.2.0` | [default.gitignore](https://github.com/edithatogo/mchs/releases/download/v0.2.0/default.gitignore) | 1 | `684888c0ebb17f374298b65ee2807526c066094c701bcc7ebbe1c1095f494fc1` |
| `v0.2.0` | [nwau_py-0.2.0-py3-none-any.whl](https://github.com/edithatogo/mchs/releases/download/v0.2.0/nwau_py-0.2.0-py3-none-any.whl) | 149,751 | `fb163753eac86aee9e41a94d473e2d6c1b2073da74489fa07ccd60b49b8775ab` |
| `v0.2.0` | [nwau_py-0.2.0.tar.gz](https://github.com/edithatogo/mchs/releases/download/v0.2.0/nwau_py-0.2.0.tar.gz) | 110,737 | `1c14e1c4109176b93d20d5f1d386a9a287a5fdc99d7a1bfc6691c08a330cf597` |

## Public dependency and cutover map

| Surface | Observed dependency | Action before privacy |
| --- | --- | --- |
| Conan and vcpkg source package | [Conan recipe](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/packaging/conan/conandata.yml) and [vcpkg port](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/packaging/vcpkg/ports/nwau-c-abi/portfile.cmake) fetch `mchs/releases/download/nwau-c-abi-v0.1.0/nwau-c-abi-0.1.0-source-r2.tar.gz`. | Mirror the original bytes at a public successor; verify digests and installation; update supported downstream recipes and retain pending external review scope. |
| Go module | [`go.mod`](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/bindings/go/go.mod) declares `github.com/edithatogo/mchs/bindings/go`; imports and the tag `bindings/go/v0.1.0` use that identity. | Qualify a destination module/import path and release; retain historical version recovery. Public proxy caching does not prove direct source access or future updates work after privacy. |
| Documentation | [README](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/README.md) names `https://edithatogo.github.io/mchs/` as the canonical docs front door. | Build and publish the destination documentation and migration guidance; verify links and source/release download paths. A private donor notice is not a public redirect. |
| Python and MCP | [`pyproject.toml`](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/pyproject.toml) retains `nwau_py`, `funding-calculator`, `mchs-mcp` and `mchs-mcp-http`; [MCP registry metadata](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/contracts/mcp/registry/server.json) retains `io.github.edithatogo/mchs` and points to MCHS. | Preserve supported public names; move future source/issue links and trusted publishing configuration. Qualify destination-built installed packages before advertising cutover. |
| Other package metadata | R, npm/WASM, NuGet/.NET, JVM, MATLAB and editor package manifests point to MCHS; the [registry runbook](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/contracts/language-registry-submissions/external-submission-runbook.md) records historical registry and external review evidence. | Reconcile each active publisher/source/homepage and supported consumer. Keep maintenance-only surfaces and external submissions explicit. Recorded historical publication is not a new live registry probe. |
| Homebrew | The live [tap formula](https://github.com/edithatogo/homebrew-mchs/blob/main/Formula/nwau-py.rb) downloads its source from `files.pythonhosted.org`; its homepage points to MCHS. | Update homepage/support metadata and check installation; do not claim this package download itself requires the MCHS repository. |
| Julia | [Consolidation assessment](https://github.com/edithatogo/mchs/blob/269d6441bcf45d516cf7c76e12066ce068f6900f/conductor/tracks/julia_monorepo_consolidation_20261101/consolidation-20261129.md) preserves standalone registered identities and monorepo consumer qualification as separate concerns. | Keep registered trees/UUIDs and rollback; move the monorepo candidate source without claiming native delivery or registry relocation from source copying. |
| Historical evidence | Original issues, PRs, workflow URLs, release pages and commit permalinks will cease to be public when MCHS becomes private. | Retain needed public source/provenance and release evidence in Dapane or an approved archive; preserve complete private history for owner recovery. This audit exports current open work, not all historical GitHub discussions/logs. |

## Retained source and execution boundaries

Inherited `.github/` files under `providers/mchs/` are historical source; GitHub does not activate them from that nested directory. Dapane CI and release integration must deliberately select the receiving working directory, paths, package provenance and required checks. This avoids accidentally treating donor publication/deployment workflows as a newly authorised deployment.

Raw source restoration, component rights, source history and the public download gates are detailed in [source and history](source-and-history.md). [Operational evidence review](operational-evidence-review.json) records the concrete screenshot exclusions and text sanitisation requirements without publishing the original identifiers. The integrator-owned [source manifest](../source-manifest.json) records the authoritative import disposition and receiving transformations.

## External owner-repository search

The [recovery and dependency receipt](release-recovery.json) records the exact
queries, inspected source commits/blob IDs and per-file assessment. Two ordinary
GitHub code searches, excluding MCHS and Dapane, yielded 34 files across 14 owner
repositories. Twenty-five files were public; two were prefix matches for a
different repository name. The 23 remaining public files include source-method
references, optional-adapter catalogues, current package metadata, a Homebrew tap
alias and maintenance inventory. Nine results in three private repositories are
omitted from this public record. Search coverage is bounded: it is not proof
that no external consumer, unindexed branch or dynamically assembled URL exists.

| Public repository / source | Observed use | Cutover implication |
| --- | --- | --- |
| [NwauCore.jl README](https://github.com/edithatogo/NwauCore.jl/blob/011f7d390877f0bb85b79d9b06a02846d9ae3f2e/README.md) | Current maintenance notice sends wrapper development and track ownership to MCHS. | Update the successor links after receiving qualification; preserve package identities and historical releases. |
| [Homebrew formula](https://github.com/edithatogo/homebrew-mchs/blob/52ef9fab01bafc0bc8b26b8640b0257538f13d78/Formula/nwau-py.rb) | MCHS is the homepage; the package downloads from `files.pythonhosted.org`. `brew tap edithatogo/mchs` names the separate `homebrew-mchs` repository. | Homepage/support handoff is needed; this is not evidence of a donor-source download dependency. |
| [Repository Standards registry](https://github.com/edithatogo/repository-standards/blob/03df51ccb1438da5ec20b25bf48a4bdb5e928fa6/registry/repositories.json) | MCHS has `support_status: active`, default branch `master`, coverage and maintenance-policy settings. | Reconcile active maintenance inventory and issue routing when retiring the donor. The migration does not change this external automation. |
| [Healthpoint registry metadata](https://github.com/edithatogo/healthpoint-rs/blob/18de17db661cea66904e6a61c2ad6521c3105076/glama.json) and [its validator](https://github.com/edithatogo/healthpoint-rs/blob/18de17db661cea66904e6a61c2ad6521c3105076/scripts/check-mcp-registry-submission.py) | Related-repository metadata, including a matching validation constant. | Update current cross-references as appropriate; no source/module fetch was observed in this usage. |
| [Closer to Whom ecosystem](https://github.com/edithatogo/closer-to-whom/blob/a08efa5be74f86c5808feb39fdc601bb28330e7c/ecosystem/github-repositories.yaml) | Optional adapter catalogue. The inspected capacity implementation and materialisation script contain no MCHS import/fetch. | Move future provider guidance without claiming an installed adapter was migrated. |
| Public Neocam code, CareOps Sim, Voiage and RAC Conformance references | Methods provenance or planned/provider-boundary descriptions. | Preserve historical pins and update current guidance. Inspected references do not establish active Git/package downloads. |
| Repository Standards assurance records and Global Medicines Atlas audit | Historic PR/issue/commit evidence links. | Preserve dated evidence and provide an accessible successor where needed; do not rewrite history into current acceptance. |

No active MCHS source/module fetch was found in the inspected external public
hits. This does not remove the donor's concrete Go module identity, release-URL
recipes, documentation and publishing handoff gates listed above.

The earlier donor registry runbook also has a dated status correction:
[ConanCenter #30262](https://github.com/conan-io/conan-center-index/pull/30262)
is now closed and unmerged (2 December 2026), and
[vcpkg #51965](https://github.com/microsoft/vcpkg/pull/51965) is closed and
unmerged (26 May 2026). Both API records currently have no head-repository
object. They are historical submissions, not evidence of an active accepted
upstream distribution. The existing local recipes still contain the original
MCHS download URLs and need deliberate disposition if supported.
