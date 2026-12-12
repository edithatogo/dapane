# Public consumer handoff patches

## Accepted handoff — 12 December 2026

[Homebrew #11](https://github.com/edithatogo/homebrew-mchs/pull/11) and
[NwauCore.jl #14](https://github.com/edithatogo/NwauCore.jl/pull/14) are merged.
The [final acceptance receipt](../external-consumers-merged.json) verifies their
exact receiving commits/blobs and all six public receiving links. Package
identities, downloads and dependency pins remain unchanged.

The [central retirement receipt](../central-retirement.json) records the final
four-field [Repository Standards #430](https://github.com/edithatogo/repository-standards/pull/430) change, including the real receiving quality
issue [Dapane #148](https://github.com/edithatogo/dapane/issues/148), and its
separate [policy-source qualification #431](https://github.com/edithatogo/repository-standards/pull/431). The original proposal below changed only
three fields and predates that receiving-issue handoff. Actual public/unarchived
settings remain as observed until the owner changes them.

## Historical proposal and initial checks

The following records the initial preparation checkpoint, before the receiving
migration and public handover. Its draft/unmerged statements are historical;
use the acceptance receipts above for the completed state. Original patch files
and their baseline receipts are preserved as prepared.

Prepared on **12 December 2026**. Two authorised guidance patches now have public
**draft PRs**: [Homebrew #11](https://github.com/edithatogo/homebrew-mchs/pull/11)
and [NwauCore.jl #14](https://github.com/edithatogo/NwauCore.jl/pull/14). Their
exact branches, blobs and PR states were read back in the
[remote handoff receipt](remote-handoff.json). Each changes one file; neither is
merged. Receiving `main` URLs still return 404, so both remain drafts pending
[Dapane PR #141](https://github.com/edithatogo/dapane/pull/141).

The Repository Standards lifecycle patch remains a local proposal and was not
applied. [The cutover record](proposed-cutover.json) preserves all source baselines
and the separate acceptance conditions.

### Changes and application conditions

| Patch | Concrete change | Merge/apply to the default branch when |
| --- | --- | --- |
| [Homebrew homepage](homebrew-mchs-homepage.patch) | Point the formula homepage at Dapane's MCHS migration guide. | The guide has merged into Dapane `main` and is publicly readable. |
| [NwauCore maintenance links](nwaucore-maintenance-links.patch) | Point current wrapper-development and owning-track guidance at `providers/mchs` in Dapane. | The receiving provider and imported Julia track have merged and their public URLs work. |
| [Repository Standards retirement](repository-standards-retirement.patch) | Change only MCHS `support_status` to `unsupported`, `maintenance_tier` to `historical`, and `canonical_status` to `superseded`. | The donor's maintenance cutover is accepted and the owner decides to retire it. Do not apply while source maintenance remains active. |

The first two patches transfer current guidance. They preserve the existing
package identities, dependency versions, source hashes, historical tags and
consumer-compatibility conditions. The registry patch records a later lifecycle
decision; it does not make that decision or qualify Dapane.

### Verified source identities

| Repository | Default-branch commit | Changed file blob |
| --- | --- | --- |
| [homebrew-mchs](https://github.com/edithatogo/homebrew-mchs/blob/52ef9fab01bafc0bc8b26b8640b0257538f13d78/Formula/nwau-py.rb) | `52ef9fab01bafc0bc8b26b8640b0257538f13d78` | `0c4ff1f56fcb72f304683cf3dcd5f0092a880761` |
| [NwauCore.jl](https://github.com/edithatogo/NwauCore.jl/blob/011f7d390877f0bb85b79d9b06a02846d9ae3f2e/README.md) | `011f7d390877f0bb85b79d9b06a02846d9ae3f2e` | `de8a9b9f65b174e973e68a29758224e2eeca0073` |
| [repository-standards](https://github.com/edithatogo/repository-standards/blob/ea335c0cead1a710bd6696f468538c7509ad277c/registry/repositories.json) | `ea335c0cead1a710bd6696f468538c7509ad277c` | `13911ab877209a83b0c60b234cd03c71904cf1f2` |

All three repositories were public and unarchived when inspected. Homebrew and
NwauCore still had the same heads as the initial dependency inventory;
Repository Standards had advanced. The two submitted patches were independently rechecked against those default
heads, their contribution guidance and PR templates before submission; neither
tree contains an AGENTS.md. A later unrelated head is a reason to rebase the
small patch, not to overwrite intervening work.

### Homebrew boundary

The checked formula fetches `nwau_py-0.2.2.tar.gz` from `files.pythonhosted.org`
with SHA-256
`c0998035a2e0ceebe913717170994ef668159c6e384524932c55c18fc1ce0480`.
That is different from the similarly named historical GitHub release asset.
The homepage edit does not replace either source or hash. The existing
`python@3.13` dependency and formula transformations also remain unchanged;
this patch does not claim that the newly imported CPython 3.15 provider was
qualified through Homebrew. `brew tap edithatogo/mchs` refers to the separate
`homebrew-mchs` repository, so it should not be renamed as part of this handoff.

### Julia boundary

The NwauCore notice retains the registered
[`NationalWeightedActivityUnitWrapper.jl`](https://github.com/edithatogo/NationalWeightedActivityUnitWrapper.jl)
route, the warning about different return values/keywords/Julia support, and the
requirement to retain each consumer's exact dependency until its own migration
checks pass. No UUID, module name, tag, registry entry, dependency pin or executable
source changes. The changed links identify where shared-wrapper work should go.

### Registry boundary

The [live schema](https://github.com/edithatogo/repository-standards/blob/ea335c0cead1a710bd6696f468538c7509ad277c/schemas/repository-entry.schema.json)
defines all three proposed enum values. The patch adds no successor, redirect,
retired or automation-disable field. It leaves Dapane's independent
`review_required` classifications, MCHS release maturity, FAIR assessment,
coverage/security settings and exceptions unchanged. Registry CRLF line endings
are preserved.

The [estate audit implementation](https://github.com/edithatogo/repository-standards/blob/ea335c0cead1a710bd6696f468538c7509ad277c/scripts/audit_estate_conformance.py)
uses lifecycle/maintenance classification as descriptive checks and maps over
every registered entry. These enum edits **do not themselves disable automated
auditing or issue routing**. Reconcile any remaining active maintenance jobs
before archiving; a genuine visibility change needs its own observed registry
update after the owner makes it.

The original `quality_issue` remains linked to MCHS #367 as historical evidence.
Any still-open scope must have a real receiving issue or preserved public record
before privacy. Do not replace that URL with an unrelated PR merely to eliminate
an old-repository string. The receiving migration inventory preserves open work;
this patch does not close or transfer issues.

### Rights and release qualification

[MCHS #432](https://github.com/edithatogo/mchs/issues/432) explicitly holds public
native delivery pending source/binary rights, applicable notices, actual locked
dependency closure and target-specific artifact/install evidence. These three
patches only change documentation or descriptive metadata. They do not distribute
native binaries, reconcile the MIT/Apache declarations, claim a new package
release, or establish Julia package interchangeability. The release hold is not
an intrinsic blocker for preparing or applying the two guidance patches once
their receiving URLs exist; it remains relevant to any actual native release.

### Applying and checking a proposal

In a clean checkout of the corresponding external repository, first read its
current `AGENTS.md`, open PRs and relevant track. Recheck the baseline file blob
and destination URLs, then run:

```sh
git apply --check /absolute/path/to/the-selected.patch
git apply /absolute/path/to/the-selected.patch
git diff --check
```

For the CRLF registry patch, use the repository's existing `cr-at-eol` whitespace
setting when checking the diff. Validate the changed MCHS entry against the exact
repository-entry schema, confirm that every other entry is unchanged, and run
the external repository's applicable acceptance checks before proposing a merge.
The two public proposals modify dedicated draft branches only. No default branch,
repository setting or retirement registry entry was changed. [Local verification](verification.json)
records initial patch/schema checks; the [remote receipt](remote-handoff.json)
records actual draft PR readback without claiming hosted acceptance or new
Homebrew/Julia runtime qualification.
