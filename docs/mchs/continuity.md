# MCHS release, source and consumer continuity

Maintained source is under `providers/mchs/`. The [receiving front door](index.md)
and [migration guide](../mchs-migration.md) cover current installation and support.
The procedures below are executable cutover steps; they do not assert that a
prepared workflow has run.

## Exact historical releases

The fixed [mirror plan](../../conductor/tracks/mchs_repository_migration_20261212/continuity/release-mirror-plan.json)
records every original asset name, source URL, byte size and SHA-256. The
[original recovery receipt](../../conductor/tracks/mchs_repository_migration_20261212/inventory/release-recovery.json)
verifies all 16 local downloads: **879,934 bytes**, matching every reported size
and SHA-256. Rebuilt packages cannot substitute for recovered historical bytes.

| Original release | Receiving historical tag | Assets |
| --- | --- | ---: |
| `nwau-c-abi-v0.1.0` | `mchs-legacy-nwau-c-abi-v0.1.0` | 4 |
| `language-interop-v0.1.0` | `mchs-legacy-language-interop-v0.1.0` | 2 |
| `v0.2.2` | `mchs-legacy-v0.2.2` | 4 |
| `v0.2.1` | `mchs-legacy-v0.2.1` | 3 |
| `v0.2.0` | `mchs-legacy-v0.2.0` | 3 |

The namespace avoids Dapane version collisions. Original filenames, embedded
notices and checksums stay unchanged. Each receiving release body records the
original tag object/commit and receiving commit, and explains that GitHub's
automatically generated source ZIP represents the receiving repository rather
than the original donor tree.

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

The local recipes retain the working donor `source-r2` URL until a successor is
verified. The archive SHA-256 is
`e42c7948828a7ea8b581782817a342db577588d9398ba683b34c45ca49ef2bf1`;
its SHA-512 is
`eda962cc2f2569f87b8c21f600e3f5abce0c46f98bf587b410e42d72c5ffe73ec717d6bc3a78ffa4009cf6c0f07edd532a86ddf54cf1eb5199c555980ddddabc`.

After publication, run:

```sh
python scripts/mchs_release_continuity.py activate-recipes --output /tmp/mchs-recipe-cutover
```

It rechecks all public successor downloads, then changes only the two known
recipe URLs and records before/after file hashes. Download checksums remain
unchanged. Commit the changes through a PR and update the provider source ledger.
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

A receiving release uses the subdirectory tag
`providers/mchs/bindings/go/v0.1.0` at a reviewed Dapane commit. Before publishing,
run module tests and build/execute the CLI from a fresh consumer outside the
checkout. Afterwards, run `go mod download` and the supported CLI check at the
public receiving tag with a fresh module cache. Source copying and warm proxy
caches do not establish that public handoff.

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
licence-preservation addition. The final receiving commit must pass the complete
verifier through `stage-go-module` before the fixed tag is published.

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
include narrow patches against exact public source blobs. Homebrew changes only
its homepage: downloads already use PyPI, and its tap alias names a separate
repository. NwauCore.jl changes current source/track guidance while preserving
registered identities. Repository Standards changes lifecycle metadata only
after retirement acceptance; those descriptive flags do not stop every audit job.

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
