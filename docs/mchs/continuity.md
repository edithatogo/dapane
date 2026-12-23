# MCHS release, source and consumer continuity

Maintained source is under `providers/mchs/`. The [receiving front door](index.md)
and [migration guide](../mchs-migration.md) cover current installation and support.
The public cutover was executed on **12 December 2026**. The committed receipts
below distinguish completed publication from earlier preparation and retain the
two readback failures and their resolutions. The procedures remain available
for independent verification.

## Exact historical releases

The fixed [mirror plan](../../conductor/tracks/mchs_repository_migration_20261212/continuity/release-mirror-plan.json)
records every original asset name, source URL, byte size and SHA-256. The
[original recovery receipt](../../conductor/tracks/mchs_repository_migration_20261212/inventory/release-recovery.json)
verifies all 16 local downloads: **879,934 bytes**, matching every reported size
and SHA-256. Rebuilt packages cannot substitute for recovered historical bytes.

| Original release | Receiving historical tag | Assets |
| --- | --- | ---: |
| `nwau-c-abi-v0.1.0` | [mchs-legacy-nwau-c-abi-v0.1.0](https://github.com/edithatogo/dapane/releases/tag/mchs-legacy-nwau-c-abi-v0.1.0) | 4 |
| `language-interop-v0.1.0` | [mchs-legacy-language-interop-v0.1.0](https://github.com/edithatogo/dapane/releases/tag/mchs-legacy-language-interop-v0.1.0) | 2 |
| `v0.2.2` | [mchs-legacy-v0.2.2](https://github.com/edithatogo/dapane/releases/tag/mchs-legacy-v0.2.2) | 4 |
| `v0.2.1` | [mchs-legacy-v0.2.1](https://github.com/edithatogo/dapane/releases/tag/mchs-legacy-v0.2.1) | 3 |
| `v0.2.0` | [mchs-legacy-v0.2.0](https://github.com/edithatogo/dapane/releases/tag/mchs-legacy-v0.2.0) | 3 |

The namespace avoids Dapane version collisions. Original filenames, embedded
notices and checksums stay unchanged. Each receiving release body records the
original tag object/commit and receiving commit, and explains that GitHub's
automatically generated source ZIP represents the receiving repository rather
than the original donor tree.

The [publication receipt](../../conductor/tracks/mchs_repository_migration_20261212/continuity/historical-releases-public.json)
records all 16 anonymous successor downloads. The successful
[publication run](https://github.com/edithatogo/dapane/actions/runs/48959921727)
used accepted main `424d059`; the first draft retains its original accepted
`d28dfdb` target. All original filenames, notices, byte sizes and digests matched.
The historical releases are not marked as the latest Dapane release.

### Prepare, publish and read back

The [historical continuity workflow](../../.github/workflows/mchs-historical-release-continuity.yml)
runs only by manual dispatch from protected `main` in `edithatogo/dapane`. Its
input selects a fixed operation; it cannot select another repository, tag,
asset set, source URL or command.

1. Run `stage-drafts`. It downloads and verifies the 16 originals, creates five
   drafts at an exact receiving commit, then downloads every uploaded asset
   again. Existing assets are never overwritten; unexpected tags, provenance,
   extra assets or changed bytes fail.
2. Review the five drafts and their receipt. Release bodies retain source
   identities, plan hash, limitations and per-asset checksums. Draft creation
   does not publish the assets.
3. Run `publish-verified`. It checks every prepared release and uploaded byte
   before publishing any draft. It never builds native code, rewrites tags,
   replaces assets or marks historical releases as the latest Dapane release.
4. Publication includes an unauthenticated download of every successor. The
   same `verify-public` check can be dispatched independently. Save the actual
   successful receipt before changing consumers or recommending donor privacy.

Local recovery and independent public readback use the same verifier:

```sh
python scripts/mchs_release_continuity.py recover --output /tmp/mchs-release-recovery
python scripts/mchs_release_continuity.py verify-public --output /tmp/mchs-public-readback
```

The first command reads MCHS; the second reads only Dapane successor URLs without
credentials. A workflow artifact has limited retention. Published GitHub assets
and committed successful receipts provide the continuing public route.

### Conan and vcpkg

The two local recipes now use the verified
[Dapane source-r2 archive](https://github.com/edithatogo/dapane/releases/download/mchs-legacy-nwau-c-abi-v0.1.0/nwau-c-abi-0.1.0-source-r2.tar.gz).
The archive SHA-256 is
`e42c7948828a7ea8b581782817a342db577588d9398ba683b34c45ca49ef2bf1`;
its SHA-512 is
`eda962cc2f2569f87b8c21f600e3f5abce0c46f98bf587b410e42d72c5ffe73ec717d6bc3a78ffa4009cf6c0f07edd532a86ddf54cf1eb5199c555980ddddabc`.

The completed cutover used:

```sh
python scripts/mchs_release_continuity.py activate-recipes --output /tmp/mchs-recipe-cutover
```

It rechecked all public successor downloads, then changed only the two known
recipe URLs. The [cutover receipt](../../conductor/tracks/mchs_repository_migration_20261212/continuity/recipes-public-cutover.json)
records their before/after file hashes. Download checksums remain unchanged, and
the provider source ledger records both adaptations in the final protected PR.
Fresh supported Conan/vcpkg consumer checks remain necessary before claiming
platform qualification.

The historical ConanCenter and vcpkg submissions are closed and unmerged. The
local recipes are not accepted registry distributions. A URL handoff does not
revive an upstream submission or settle external toolchain policy. See
[packaging readiness](../../providers/mchs/packaging/README.md).

## Go module continuity

The receiving path is
`github.com/edithatogo/dapane/providers/mchs/bindings/go`. The historical identity
was `github.com/edithatogo/mchs/bindings/go`, tagged `bindings/go/v0.1.0`.
The original object remains recoverable in the retained private donor.

The [receiving Go release](https://github.com/edithatogo/dapane/releases/tag/providers/mchs/bindings/go/v0.1.0)
uses subdirectory tag `providers/mchs/bindings/go/v0.1.0` at
`424d059faa6efeb39692d8ad84e0441921d6a9fb`. Both a fresh local anonymous consumer
and the [hosted readback](https://github.com/edithatogo/dapane/actions/runs/48960363143)
passed `go mod download`, exact-origin/module checks, tests and a synthetic CLI
roundtrip with a new module cache and checksum database verification enabled.
Their [receipts are byte-identical](../../conductor/tracks/mchs_repository_migration_20261212/continuity/go-module-public-hosted.json).

The same continuity workflow provides `stage-go-module`, `publish-go-module`
and `verify-go-module`. It tests and builds the public receiving module by exact
commit in a new cache without credentials, exercises a synthetic CLI roundtrip,
and creates only the fixed Go handoff draft. Publication requires matching source
and provenance, then repeats the fresh consumer check at `v0.1.0`. Go checksum
database verification stays enabled. A source-only prerelease is not native
calculator qualification.

The module carries the original provider MIT notice in its own `LICENSE`.
The consumer verifier checks those exact bytes. Without that file, Go's
subdirectory-module ZIP builder can copy the receiving repository's different
root licence. The [candidate readback](../../conductor/tracks/mchs_repository_migration_20261212/continuity/go-public-candidate-check.json)
records the earlier public source/CLI check at `1145770`; it predates this
licence-preservation addition. The final staging and public receipts verify the
original MIT bytes, SHA-256
`318658ba8658ed8276f41bc17c63c13ce6a1dfdbe393ad1d7140539b81bca728`.

The first publish operation created the correct public Go release and tag but
failed on an immediately empty anonymous tag lookup. It was not rerun as a
publication. Fresh read-only local and hosted verification established the
published state. The final script repair retries only absent public-tag reads
for up to five attempts; wrong visible identity, provenance and duplicate-tag
checks still fail. [Publication run evidence](../../conductor/tracks/mchs_repository_migration_20261212/continuity/publication-runs.json)
retains the failure and successful follow-through separately.

Consumers must change their import prefix. Public Go proxies may retain an old
version but cannot guarantee future direct access to a private donor. Private
history provides owner recovery, not a public redirect for the old module path.

## Private history and source recovery

The owner will retain MCHS as a private archived repository. That intact GitHub
repository remains the durable authorised recovery origin; the migration does
not delete it or publish unsanitised history in Dapane. The
[original ref inventory](../../conductor/tracks/mchs_repository_migration_20261212/inventory/refs-and-history.json)
preserves 17 branch heads, six tag objects and the default alias. Capture final
handoff refs as well, retaining original pinned identities.

The [recovery tool](../../scripts/mchs_history_recovery.py) prepares a private
bundle from a full donor clone, preserving current refs plus an isolated
namespace for each original pinned ref. It never edits donor refs or uploads
data. Verification creates a fresh isolated bare clone, runs
`git fsck --full --strict`, compares all recorded refs and checks every original
source blob against its inventoried byte size and SHA-256.

The [local recovery receipt](../../conductor/tracks/mchs_repository_migration_20261212/continuity/history-recovery-local.json)
records a completed independent restoration: 48 refs and all 7,764 regular donor
files, including the final handoff commit. A 976-file selected source pack was
materialised privately. The [bounded calculator check](../../conductor/tracks/mchs_repository_migration_20261212/continuity/source-pack-calculator-check.json)
then reproduced three retained acute-2025 synthetic cases using an isolated
installed consumer and the restored tables, with no donor-checkout or network
read. This verifies the selected restore/use route, not every calculator or
clinical outcome.

```sh
python scripts/mchs_history_recovery.py prepare \
  --source-checkout /private/mchs \
  --bundle /private/recovery/mchs-history.bundle \
  --receipt /private/recovery/history-recovery.json
python scripts/mchs_history_recovery.py verify \
  --bundle /private/recovery/mchs-history.bundle \
  --receipt /private/recovery/history-recovery.json \
  --source-pack /private/recovery/restored-source-pack
```

The optional materialised pack contains selected SAS/Excel calculator source and
data. Every donor blob is checked, but operational screenshots and Scorer native
runtimes/models are not materialised. Those remain recoverable in private
history. No recovered code or archive member is executed. Set `NWAU_SOURCE_ROOT`
to the pack for separately authorised calculator checks; byte recovery alone
does not establish formula correctness.

The bundle contains unsanitised operational history and third-party raw inputs.
Keep it private; it is never part of the public release workflow. Git bundles do
not include the separate Conductor submodule database, GitHub issues/reviews,
release assets or Actions logs. The retained donor preserves its GitHub records
for authorised recovery. Current open work and required public provenance are
copied separately into the migration inventory.

## External consumer handoff

[Reviewed proposals](../../conductor/tracks/mchs_repository_migration_20261212/continuity/external-consumers/README.md)
include narrow patches against exact public source blobs.
[Homebrew #11](https://github.com/edithatogo/homebrew-mchs/pull/11) and
[NwauCore.jl #14](https://github.com/edithatogo/NwauCore.jl/pull/14) are merged.
The [acceptance receipt](../../conductor/tracks/mchs_repository_migration_20261212/continuity/external-consumers-merged.json)
checks their final blobs, preserves concurrent accepted changes and verifies all
six receiving links. Homebrew changed only its homepage; downloads already use
PyPI, and its tap alias names a separate repository. NwauCore.jl changed current
source/track guidance while preserving registered identities.

Repository Standards records MCHS as historical and superseded, with its quality
work owned by Dapane #148. The final retirement receipt records the protected
registry integration and policy qualification. These descriptive fields do not
disable every observer. Scheduled collectors already handle live archived or
private repositories according to their existing scope; retained inventory and
authorised private reads are not active public download dependencies.

These documentation and historical-recovery steps do not require new native
binary delivery under [Dapane #142](https://github.com/edithatogo/dapane/issues/142)
(originally MCHS #432). Preserve that issue's rights, notice, dependency and
platform acceptance criteria separately. The licence discrepancy remains visible
in the recovered C-ABI source and release notes; no relicensing is inferred.

## Retirement evidence

Record actual public readback, consumer/tag outcomes, final donor refs, private
restoration and issue ownership in the [retirement receipt](../../conductor/tracks/mchs_repository_migration_20261212/verification.md).
Archive and privacy are separate decisions. Prepared workflows become completed
cutover only when the hosted actions, consumer checks and protected receiving
merge have actually succeeded.
