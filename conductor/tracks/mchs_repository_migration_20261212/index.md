# MCHS repository migration into Dapane

Status: completed

Track: `mchs_repository_migration_20261212`

The owner instructed on 12 December 2026 that `edithatogo/mchs` migrate into
`edithatogo/dapane`, with an evidence-based recommendation before the owner
makes the donor private and archives it. This supersedes the earlier decision
to retain the provider in a separate repository. It preserves its domain
boundary and existing public interfaces.

- [Specification](spec.md)
- [Execution plan and retirement gates](plan.md)
- [Metadata](metadata.json)
- [Verification and owner retirement decision](verification.md)
- [Machine-readable readiness receipt](continuity/retirement-readiness.json)
- [User migration guide](../../../docs/mchs-migration.md)
- [Complete source disposition manifest](source-manifest.json)
- [Open work, releases and public consumers](inventory/issues-and-releases.md)
- [Receiving issue handoff and preserved discussions](inventory/issue-handoff.md)
- [Source and history preservation](inventory/source-and-history.md)
- [Existing source adapter](../mchs_source_adapters_20261108/index.md)
- [Receiving Julia validation follow-up and remaining coverage](validation-transfer.md)
- [Related repository delivery and retirement audit](related-repositories.md)

The source migration and bounded receiving surfaces above remain accepted.
The Julia follow-up was accepted in [PR #180](https://github.com/edithatogo/dapane/pull/180)
and qualified on receiving main `b22505e66577e085da529d4fc83208413f160023`:
all 48 checks passed, including all three installed platforms, four disposable
registry routes and the fixed synthetic transfer. Completion is bounded to this
plan; broader retained validation and release/consumer requirements stay with
the linked receiving issues.

The migration integrator owns `providers/mchs/`, this track and the necessary
shared documentation/CI integration. Other open workstreams remain independent.
The repository setting changes are reserved for the owner after the gates pass.
