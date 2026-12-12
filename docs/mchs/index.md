# MCHS provider documentation

This is the receiving documentation front door for the MCHS provider in Dapane.
The [migration guide](../mchs-migration.md) records installation, source-data
configuration and the limits of current qualification. Integration and retirement
status remain in the [migration receipt](../../conductor/tracks/mchs_repository_migration_20261212/verification.md).

| Need | Start here |
| --- | --- |
| Install the receiving Python provider | [Installation and public names](../mchs-migration.md#install-from-the-receiving-source) |
| Find calculator code and its limits | [Provider README](../../providers/mchs/README.md), [support matrix](../../providers/mchs/contracts/support/support-matrix.json) |
| Use the CLI and file contract | [Interop documentation](../../providers/mchs/contracts/interop/README.md) |
| Use the MCP service | [MCP contract](../../providers/mchs/contracts/mcp/README.md) |
| Find Go wrapper source | [Go binding](../../providers/mchs/bindings/go/README.md) |
| Find Julia wrapper source and retained identities | [Julia binding](../../providers/mchs/julia-binding/README.md) |
| Restore official reference inputs | [Historical source data](../mchs-migration.md#historical-source-data), [recovery procedure](continuity.md#private-history-and-source-recovery) |
| Recover original packages or update package-manager URLs | [Release and consumer continuity](continuity.md) |
| Follow open work from MCHS | [Preserved issue backlog and ownership](../../conductor/tracks/mchs_repository_migration_20261212/inventory/issues-and-releases.md) |

Python imports remain `nwau_py`. Commands remain `funding-calculator`, `mchs-mcp`
and `mchs-mcp-http`. These identities are distinct from Dapane's package and
numerical core. The provider retains its calculator/year-specific validation
boundaries and source-data requirements.

## Versioned guides

The retained [Starlight source](../../providers/mchs/docs-site/src/content/docs/index.mdx)
contains the historical tutorials and versioned material. Its donor deployment
workflow is nested archival source; it does not deploy receiving documentation.
The former `edithatogo.github.io/mchs` site is a historical address and may stop
being public when the donor becomes private. The source guides and this front
door remain readable directly in Dapane. A separate receiving Pages deployment
must not be claimed from source configuration alone.

## Releases and notices

The [historical recovery plan](../../conductor/tracks/mchs_repository_migration_20261212/continuity/release-mirror-plan.json)
preserves all 16 published donor assets byte-for-byte. Planned successor URLs are
not published downloads; use the anonymous readback receipt described in
[continuity](continuity.md) to establish availability.

The [MIT licence](../../providers/mchs/LICENSE), Rust declarations and third-party
notices are retained. Native redistribution work in
[MCHS #432](https://github.com/edithatogo/mchs/issues/432) remains in the receiving
backlog. Historical asset recovery does not authorise new native builds, resolve
the licence discrepancy, qualify calculator parity or change source rights.
