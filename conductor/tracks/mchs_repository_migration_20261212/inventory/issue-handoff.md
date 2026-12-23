# MCHS open-issue handoff

Completed on **12 December 2026**. This receipt records the migration of open work; the repository retirement decision remains in [the migration verification](../verification.md).

## Outcome

All **36 open MCHS issues** now have a distinct, open receiving issue in Dapane: **#142–#177**. Their **24 historical comments** are preserved as attributed, dated, sanitized snapshots inside the receiving issue bodies. Each receiving title, open state and complete rendered body was read back through GitHub and matched the prepared SHA-256 digest. The [machine-readable mapping](issue-handoff.json) records every source and destination identity and digest.

No donor issue was edited or closed. The handoff carries unresolved work forward; it does not satisfy the source acceptance criteria. In particular, [MCHS #432](https://github.com/edithatogo/mchs/issues/432) continues as [Dapane #142](https://github.com/edithatogo/dapane/issues/142) with its native redistribution rights and release-notice hold explicitly preserved. Relocating source and mirroring previously published historical assets do not qualify or authorize a new native package publication.

## Source and destination reconciliation

The live MCHS inventory contained exactly 36 open issues and 24 comments. Before creation, the original issue bodies matched the SHA-256 identities in [source-audit.json](source-audit.json); titles, states, update times and comment counts also matched. Comment IDs, authors, dates, source URLs and original-body hashes matched [open-issue-comments.json](open-issue-comments.json). The full source comparison was repeated after creation and found no changes. Only the sanitized snapshot bodies were published.

The complete pre-write Dapane listing contained 141 issue/PR items and three actual issues: open #6 and #123, and closed #19. None fully preserved a donor scope. [Dapane #123](https://github.com/edithatogo/dapane/issues/123) retains its distinct provider-boundary and installed-replay work. [Dapane #6](https://github.com/edithatogo/dapane/issues/6) remains the live Renovate dashboard; [receiving #145](https://github.com/edithatogo/dapane/issues/145) preserves MCHS #376 as a provider dependency-reconciliation follow-up rather than creating another live bot dashboard. A fresh pre-write listing found no existing handoff markers. The final listing contained exactly one marker for each of the 36 source issues, with no duplicates.

## Preservation format and privacy

Each receiving issue includes the source link, original author, original creation/update dates and an explicit unresolved-work statement. Original descriptions and comments are kept verbatim from the sanitized snapshots in Markdown fences, with a separate attributed section for each historical comment. This preserves original issue-number references, repository-relative paths and bot checkbox instructions as historical text. Original source authors are attributed; the newly created issue is not represented as their newly authored post.

The existing inventory's synthetic/nondeployable replacements for concrete live tenant, account and application identifiers are retained. Historical operational excerpts are explicitly labelled as unsuitable for deployment configuration. The private replacement map and unsanitized original bodies were not published. Original-body hashes, sanitized-body hashes and exact rendered receiving-body hashes remain separately identified in the JSON receipt.

## One-to-one mapping

All receiving issues below were open at final readback. “Comments” counts attributed historical comment snapshots in the receiving body, not newly posted GitHub comments.

| MCHS issue | Dapane issue | Preserved scope | Comments |
| --- | --- | --- | ---: |
| [#432](https://github.com/edithatogo/mchs/issues/432) | [#142](https://github.com/edithatogo/dapane/issues/142) | Qualify Julia native binary redistribution rights and release notices | 2 |
| [#424](https://github.com/edithatogo/mchs/issues/424) | [#143](https://github.com/edithatogo/dapane/issues/143) | Qualify Parquet encrypted Bloom-filter exposure and RustSec dependency findings | 1 |
| [#396](https://github.com/edithatogo/mchs/issues/396) | [#144](https://github.com/edithatogo/dapane/issues/144) | Reconcile current-year costing, runtime and repository backlog | 2 |
| [#376](https://github.com/edithatogo/mchs/issues/376) | [#145](https://github.com/edithatogo/dapane/issues/145) | Dependency update dashboard | 0 |
| [#373](https://github.com/edithatogo/mchs/issues/373) | [#146](https://github.com/edithatogo/dapane/issues/146) | Testing: adopt bounded test-acceleration profiles | 0 |
| [#368](https://github.com/edithatogo/mchs/issues/368) | [#147](https://github.com/edithatogo/dapane/issues/147) | [Quality frontier] Complete evidence-based repository hardening | 0 |
| [#367](https://github.com/edithatogo/mchs/issues/367) | [#148](https://github.com/edithatogo/dapane/issues/148) | [Quality frontier] Maximise security and solo-maintainer context | 3 |
| [#366](https://github.com/edithatogo/mchs/issues/366) | [#149](https://github.com/edithatogo/dapane/issues/149) | [Quality frontier] Close warranted testing and CI/CD gaps | 2 |
| [#359](https://github.com/edithatogo/mchs/issues/359) | [#150](https://github.com/edithatogo/dapane/issues/150) | Registry: prepare JOSS submission readiness | 2 |
| [#358](https://github.com/edithatogo/mchs/issues/358) | [#151](https://github.com/edithatogo/dapane/issues/151) | Registry: assess RRID eligibility and evidence | 2 |
| [#357](https://github.com/edithatogo/mchs/issues/357) | [#152](https://github.com/edithatogo/dapane/issues/152) | Registry: archive releases with Software Heritage | 2 |
| [#356](https://github.com/edithatogo/mchs/issues/356) | [#153](https://github.com/edithatogo/dapane/issues/153) | track: Research software registry readiness | 0 |
| [#355](https://github.com/edithatogo/mchs/issues/355) | [#154](https://github.com/edithatogo/dapane/issues/154) | Track: Adopt shared code-scanning gate | 0 |
| [#354](https://github.com/edithatogo/mchs/issues/354) | [#155](https://github.com/edithatogo/dapane/issues/155) | bug: reconcile branch workflow files with current GitHub Actions hardening | 0 |
| [#353](https://github.com/edithatogo/mchs/issues/353) | [#156](https://github.com/edithatogo/dapane/issues/156) | feat: add worked-example scenario and sensitivity report | 0 |
| [#352](https://github.com/edithatogo/mchs/issues/352) | [#157](https://github.com/edithatogo/dapane/issues/157) | feat: add public dataset disclosure-risk and safe-output policy | 0 |
| [#351](https://github.com/edithatogo/mchs/issues/351) | [#158](https://github.com/edithatogo/dapane/issues/158) | feat: add worked-example surface conformance harness | 0 |
| [#350](https://github.com/edithatogo/mchs/issues/350) | [#159](https://github.com/edithatogo/dapane/issues/159) | feat: add reusable public dataset provenance and data-quality report contract | 0 |
| [#349](https://github.com/edithatogo/mchs/issues/349) | [#160](https://github.com/edithatogo/dapane/issues/160) | feat: add public dataset downloader and cache guard | 0 |
| [#348](https://github.com/edithatogo/mchs/issues/348) | [#161](https://github.com/edithatogo/dapane/issues/161) | feat: add public dataset suitability registry | 0 |
| [#347](https://github.com/edithatogo/mchs/issues/347) | [#162](https://github.com/edithatogo/dapane/issues/162) | feat: add FHIR and MEDS public dataset interop worked examples | 0 |
| [#346](https://github.com/edithatogo/mchs/issues/346) | [#163](https://github.com/edithatogo/dapane/issues/163) | feat: add MIMIC-IV-ED public dataset worked example | 0 |
| [#333](https://github.com/edithatogo/mchs/issues/333) | [#164](https://github.com/edithatogo/dapane/issues/164) | track: Repo Health 9 9 Power Platform Completion 20260521 | 0 |
| [#304](https://github.com/edithatogo/mchs/issues/304) | [#165](https://github.com/edithatogo/dapane/issues/165) | track: conda-forge Feedstock Submission | 0 |
| [#299](https://github.com/edithatogo/mchs/issues/299) | [#166](https://github.com/edithatogo/dapane/issues/166) | track: R CRAN Registry Submission | 0 |
| [#267](https://github.com/edithatogo/mchs/issues/267) | [#167](https://github.com/edithatogo/dapane/issues/167) | track: Power Platform Operational Evidence | 0 |
| [#209](https://github.com/edithatogo/mchs/issues/209) | [#168](https://github.com/edithatogo/dapane/issues/168) | chore: automate IHACPA source and license audit with track and issue drafting | 0 |
| [#208](https://github.com/edithatogo/mchs/issues/208) | [#169](https://github.com/edithatogo/dapane/issues/169) | feat: add optional ONNX export and parity validation for formula IR | 0 |
| [#207](https://github.com/edithatogo/mchs/issues/207) | [#170](https://github.com/edithatogo/dapane/issues/170) | feat: add JSON AST formula IR for calculator formulas | 0 |
| [#206](https://github.com/edithatogo/mchs/issues/206) | [#171](https://github.com/edithatogo/dapane/issues/171) | feat: support pluggable AR-DRG grouper providers without redistributing proprietary logic | 0 |
| [#205](https://github.com/edithatogo/mchs/issues/205) | [#172](https://github.com/edithatogo/dapane/issues/172) | feat: enrich public classification mapping metadata and local mapping hooks | 0 |
| [#204](https://github.com/edithatogo/mchs/issues/204) | [#173](https://github.com/edithatogo/dapane/issues/173) | feat: add local-only licensed asset registry and restricted-asset guards | 0 |
| [#203](https://github.com/edithatogo/mchs/issues/203) | [#174](https://github.com/edithatogo/dapane/issues/174) | feat: publish generated calculator capability matrix and runtime support status | 0 |
| [#202](https://github.com/edithatogo/mchs/issues/202) | [#175](https://github.com/edithatogo/dapane/issues/175) | feat: incorporate redistributable IHACPA calculator surfaces by year and stream | 0 |
| [#201](https://github.com/edithatogo/mchs/issues/201) | [#176](https://github.com/edithatogo/dapane/issues/176) | bug: single-source IHACPA pricing constants and correct NEP25 | 1 |
| [#150](https://github.com/edithatogo/mchs/issues/150) | [#177](https://github.com/edithatogo/dapane/issues/177) | [Power Platform blocker] service URL and API key required for connector connection | 7 |

## Executed checks

- Independent Python SHA-256 checks matched all 36 prepared receiving bodies, all sanitized source descriptions and all 24 sanitized comments; every original sanitized payload appeared verbatim in its receiving body. The largest receiving body was 24,039 UTF-8 bytes.
- Every create operation returned a new issue identity, and each issue was read back before its mapping was marked complete. The mapping was checkpointed after each creation and verification.
- Final GitHub readback at `2026-12-12T08:20:48Z` matched all 36 receiving titles, open states and rendered-body hashes. Final source comment reconciliation completed at `2026-12-12T08:21:37Z`.
- The destination scope is issue creation only. Donor state changes, implementation completion, repository archival and visibility changes are outside this receipt.
