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
| Follow open work from MCHS | [Preserved issue backlog and ownership](../../conductor/tracks/mchs_repository_migration_20261212/inventory/issue-handoff.md) |

Python imports remain `nwau_py`. Commands remain `funding-calculator`, `mchs-mcp`
and `mchs-mcp-http`. These identities are distinct from Dapane's package and
numerical core. The provider retains its calculator/year-specific validation
boundaries and source-data requirements.

## Versioned guides

The retained [Starlight source](../../providers/mchs/docs-site/src/content/docs/index.mdx)
contains the tutorials and versioned material. Dapane's receiving
[documentation workflow](../../.github/workflows/mchs-docs.yml) renders it at
[the public MCHS guides](https://edithatogo.github.io/dapane/mchs/).
The [deployment and anonymous readback record](../../conductor/tracks/mchs_repository_migration_20261212/continuity/docs-pages.md)
binds the live pages to the successful protected-main build and its exact bytes.
The nested donor workflow remains historical. The former
`edithatogo.github.io/mchs` address may stop being public when the donor becomes
private. The receiving source guides and this front door stay readable in Dapane.

## Releases and notices

The [historical recovery plan](../../conductor/tracks/mchs_repository_migration_20261212/continuity/release-mirror-plan.json)
preserves all 16 published donor assets byte-for-byte. The five historical
releases are now public under Dapane, and every asset passed an anonymous
checksum readback. [Continuity](continuity.md) lists their tags, the published Go
module and the completed consumer handoffs.

The [MIT licence](../../providers/mchs/LICENSE), Rust declarations and third-party
notices are retained. Native redistribution work in
[Dapane #142](https://github.com/edithatogo/dapane/issues/142) (originally MCHS #432) remains in the receiving
backlog. Historical asset recovery does not authorise new native builds, resolve
the licence discrepancy, qualify calculator parity or change source rights.
