# Related MCHS repository disposition

Observed: **12 December 2026**. Receiving baseline:
`ca20be9ea528f1aedaad9e0d96a468a269b55119`.

The owner requested completion of the receiving validation follow-up and a check
for other MCHS-related repositories requiring migration and eventual privacy or
archival. This is a public-source and repository-metadata audit. It changes no
repository setting and creates no new retirement acceptance. The
[machine-readable receipt](related-repositories.json) retains exact identities,
links and limits. The [Julia validation follow-up](validation-transfer.md)
remains in the existing migration and testing lane.

## Direct repositories

| Repository | Current observation and role | Required disposition |
| --- | --- | --- |
| [mchs](https://github.com/edithatogo/mchs) | Repository metadata now reports private and unarchived. No private source, branches, issues or PRs were inspected. | Preserve the existing accepted migration and [owner retirement packet](continuity/retirement-readiness.json). It requires the intact donor as the authorised recovery origin; no separate durable backup or deletion authority is established. The remaining archive action belongs to the owner under that packet. This audit does not repeat migration or change its acceptance. |
| [NationalWeightedActivityUnitWrapper.jl](https://github.com/edithatogo/NationalWeightedActivityUnitWrapper.jl) | Public, unarchived; main `6be2560f1b8068104286797c67335d89e10a580d`. It remains the registered package source. | Preserve public access until original-object preservation, a qualified receiving source/registry route, old-version rollback and consumer disposition are accepted. The disposable rehearsal does not perform that migration. |
| [NwauCore.jl](https://github.com/edithatogo/NwauCore.jl) | Public, unarchived; main `acc17c25b51daa1af60711de227913c07f55d164`. It remains a distinct direct-Git compatibility origin. | Reuse the merged maintenance/guidance handoff. Resolve exact-ref consumers and preserve the original package identity/source/history before a separate retirement decision. No such acceptance receipt was found in the inspected public records. |
| [mchs-swift](https://github.com/edithatogo/mchs-swift) | Public, unarchived; main `028da6e1c320be1bfa629a1c02997c953965d84a`. Its deprecated SwiftPM interface package remains publicly listed. Its Swift source is absent from the committed Dapane tree. | The existing Swift/package owner must record source/history retention, public package URL and index disposition, consumer continuity or supported withdrawal, and separate archive/privacy acceptance. Do not infer completion from deprecated status or create a new implementation from this audit. |
| [homebrew-mchs](https://github.com/edithatogo/homebrew-mchs) | Public, unarchived; main `54b5ff3bdd4a28c815ec0950ddce3a154491f56d`. Active `brew tap edithatogo/mchs` delivery repository. | Retain the tap while that installation identity is supported. Its merged homepage handoff to Dapane is complete; source downloads remain on PyPI. A replacement tap and qualified installation/consumer handoff would be needed before removing this public route. |

The additional four public repositories are not collectively ready to become
private and archived. A public archive preserves source readability while
freezing maintenance; privacy removes anonymous access. Each needs its own
delivery and maintenance disposition. No repository setting was changed here.

## Julia identities and live registry source

[General's package record](https://github.com/JuliaRegistries/General/blob/master/N/NationalWeightedActivityUnitWrapper/Package.toml)
still specifies `https://github.com/edithatogo/NationalWeightedActivityUnitWrapper.jl.git`.
The inspected Package.toml blob is `2a84cd45ab8bd5df561d20c12bbf9c38d8ed3160`.
[Versions.toml](https://github.com/JuliaRegistries/General/blob/master/N/NationalWeightedActivityUnitWrapper/Versions.toml),
blob `ce218fa01667392daa22a00ceeb00edc107749d7`, retains version `0.1.0`
with tree `bb22d4bd44689549064bd441092fd540b5d852cf`.

| Package | UUID | Preserved receiving boundary |
| --- | --- | --- |
| NationalWeightedActivityUnitWrapper | `58dad789-f56a-4ab3-a66f-c15139bf9cbe` | Registered 0.1.0 remains available at its original source; Dapane's candidate is under `providers/mchs/julia-binding`. |
| NwauCore | `69dd8659-98b3-47a3-b428-c6dad20e2275` | Earlier direct-Git identity and module remain distinct; copying the registered wrapper does not migrate these consumers. |

The current [NwauCore guidance](https://github.com/edithatogo/NwauCore.jl/blob/acc17c25b51daa1af60711de227913c07f55d164/README.md)
and [Project.toml](https://github.com/edithatogo/NwauCore.jl/blob/acc17c25b51daa1af60711de227913c07f55d164/Project.toml)
preserve that distinction. [PR #14](https://github.com/edithatogo/NwauCore.jl/pull/14)
and the earlier notice are already merged; no notice or installed replay is
repeated here. Differences in return contracts, keyword arguments and supported
Julia versions still require consumer-specific acceptance before a repin.

The registered repository's [PR #12](https://github.com/edithatogo/NationalWeightedActivityUnitWrapper.jl/pull/12)
advanced only security-maintenance configuration. Its exact tag, commit and
registered tree remain unchanged. The [receiving rehearsal receipt](validation-transfer.md#registered-repository-pin-refresh)
records the strict head-pin refresh without relaxing its identity assertions.

## Swift source and index receipt

The current [Swift Package Index PackageList entry](https://github.com/SwiftPackageIndex/PackageList/blob/bb29a7b9222bbbb26b0caf846c00e3065c625b02/packages.json#L3112)
contains `https://github.com/edithatogo/mchs-swift.git`. At that exact main
`bb29a7b9222bbbb26b0caf846c00e3065c625b02`, packages.json blob
`4d0c911216705d9997b90e34c0c99fa16833c8e3` has 12,776 entries and one
`edithatogo/mchs-swift` match. This resolves the conflicting historical list
observations. It establishes membership only, not an indexed version or successful
installed consumer.

The Swift `v0.1.0` ref resolves to commit
`9fe5dfb794da1f2cb6b2582b7dd85605af6833a7`, tree
`67072e96c662f20d0ff769381fa5b7671f3f092a`.
Its [Package.swift](https://github.com/edithatogo/mchs-swift/blob/9fe5dfb794da1f2cb6b2582b7dd85605af6833a7/Package.swift)
blob is `8d69a14baa7b69dc058dc33511be260f22e4d726`; its
[adapter.swift](https://github.com/edithatogo/mchs-swift/blob/9fe5dfb794da1f2cb6b2582b7dd85605af6833a7/Sources/MCHSBind/adapter.swift)
blob is `d4f015f7ddb69786ff766d03c4e78c0d5e812c13`. Both match current main.

The package declares the MCHSBind library, request/response/diagnostic/provenance
types and an asynchronous BindingAdapter protocol. It has no concrete calculator
or transport implementation and no test target. The current committed Dapane
tree contains no Swift files or either exact blob, and its source ledger has no
Swift import mapping. Historical pointers to `bindings/swift/Package.swift` do
not constitute preservation of that absent package. This audit did not examine
every historical Dapane Git object or execute a Swift build.

The existing draft [Swift security PR #4](https://github.com/edithatogo/mchs-swift/pull/4)
retains its owner. The existing deprecated Swift/package lane owns the required
source and consumer disposition.

## Related repositories that retain separate ownership

- [microcosting_healthworkforce](https://github.com/edithatogo/microcosting_healthworkforce)
  is an active specialist provider at `83324e995dfbfdb1effc5d27f9c9e3e7d3eec8f9`,
  public and unarchived. Its [Dapane PR #135](https://github.com/edithatogo/dapane/pull/135)
  owns the receiving pin update. It is not an additional MCHS donor.
- [f7fztfn9vz](https://github.com/edithatogo/f7fztfn9vz) is public Sonatype
  `io.github.edithatogo` namespace-verification infrastructure. Only metadata was
  inspected. The shared publishing owner must determine whether its public
  presence is still needed; no retirement recommendation follows here.
- The recorded `mchs-power-platform-alm` boundary has no provisioned standalone
  remote in the imported [manifest](../../../providers/mchs/power-platform/repository/subrepo-manifest.json).
  It is not an evidenced repository retirement target.
- Shared assurance, domain providers and consumers retain their owners under
  the [ecosystem map](../../ecosystem.md). This includes repository-standards,
  Workforce, genomics, reimbursement-atlas, CareOps and ontology/process owners.
  An MCHS reference is not evidence that their repositories should be retired.

The ecosystem map already has conditional entries for `hwcc`, `cobra-costing`,
CareOps costing predecessors and the genomics tutorial/checklist repositories.
Those are separate existing migration/research decisions. This audit does not
reclassify them, inspect private material or claim their acceptance gates passed.

## Next acceptance actions

1. Complete exact-head hosted qualification of the existing receiving Julia
   follow-up, with the numerical and native-delivery boundaries preserved.
2. In the existing Julia lane, retain original Git objects, distinct identities
   and registered/direct-Git consumer contracts before proposing production
   registry or source-route changes. Such changes remain separate owner actions.
3. In the existing Swift/package lane, decide whether to retain the public
   compatibility origin or qualify a successor/withdrawal, preserving the exact
   released interface source and history.
4. Keep Homebrew active while its advertised tap is supported. Reuse its merged
   homepage handoff without a duplicate change.

No native binary publication, licence decision, registry change, consumer repin,
tag/UUID edit, private-content read, external contact or retirement action was
performed. The bounded public search cannot prove that unindexed or local
consumers do not exist.
