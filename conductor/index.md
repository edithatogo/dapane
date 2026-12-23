# Dapane Conductor

This is the authoritative index for Dapane's project context and execution plan.
The setup is dated **8 November 2026**. Shared-framework coordination now lives
here; specialist implementations, ontology semantics and reporting sources retain
their repository owners.

## Project context

| Document | Purpose |
| --- | --- |
| [Product](product.md) | Users, outcomes, scope and initial delivery boundary |
| [Product guidelines](product-guidelines.md) | Inputs, results, explanations and research claims |
| [Requirements](requirements.md) | Stable RQ identifiers and acceptance criteria |
| [Design](design.md) | Architecture, records, numeric rules and adapter contracts |
| [Decisions](decisions.md) | Architectural choices and unresolved implementation decisions |
| [Technology stack](tech-stack.md) | Selected directions, dependency qualification and actual tooling |
| [Workflow](workflow.md) | Agent-executable tasks, evidence, review and synchronisation |
| [Parallel ownership](parallel-ownership.md) | Seven bounded lane owners, pinned baseline, shared interfaces and integrator-only changes |
| [Roadmap PR intake](roadmap-intake-2026-11-15.md) | Exact published lane heads, shared integration, executed qualification and remaining owner/upstream gates |
| [Style guides](code_styleguides/index.md) | Rust, Python, FFI and documentation conventions |
| [Repository map](repository-map.md) | Actual files, provenance and planned implementation areas |
| [Ecosystem](ecosystem.md) | Source owners, provider readiness, migration and rollback |
| [Research and validation](research-validation.md) | Independent cases, comparators and frontier hypotheses |

## Execution

- [Implemented contract 0.1](../docs/contract-v0.1.md), [quickstart](../docs/quickstart.md) and [runtime verification](../docs/runtime-verification.md): the working bounded Rust/CLI/Python candidate.
- [Event/process/object model](../docs/event-process-object-model.md) and [provider boundaries](../docs/provider-boundaries.md): independent core and optional Kairos/provider integration.
- [Installed workforce and genomics consumers](../docs/python-provider-verification.md): dated quotation composition, canonical/legacy imports and selected historical-workbook qualification.
- [Published artifacts](../docs/release-assurance.md#published-artifacts) records current downloads, qualified source revisions and verification.
- [Historical release handoff and qualification](../docs/release-handoff-2026-11-15.md): incorporated archives, exact hosted baseline, distribution notices and the gates recorded at handoff.
- [Post-merge `main` release qualification and attestation](../docs/release-qualification-2026-11-19.md): `0658d94` verified matrix, exact-artifact providers, signed provenance and cancelled central offline security status.
- [Qodana OpenGrep supplemental assurance (30 Nov 2026)](evidence/opengrep-qodana-20261130.md): pinned rule profiles, aggregate local evidence and the bounded integrator handoff.

- [Roadmap](roadmap.md): capability milestones and optional delivery paths.
- [Track registry](tracks.md): status and entry points for all tracks.
- [Archived setup record](tracks/conductor_setup_20261108/index.md): the completed initialisation, review and retained evidence.
- [Core contracts](tracks/core_contracts_20261108/index.md): request profiles 0.1/0.2, [run-bundle profile 0.1](../docs/run-bundle-v0.1.md), independent reference cases and retained review records. [Verification](tracks/core_contracts_20261108/verification.md) records the checked revision and qualification limits.
- [Rust kernel](tracks/rust_kernel_20261108/index.md): exact valuation/allocation, bounded [interval profile 0.1](../docs/interval-contract-v0.1.md), dependency qualification and [installed-artifact evidence](tracks/rust_kernel_20261108/verification.md).
- [Setup verification record](verification.md): historical Conductor setup checks and their limits.
- [Archive policy](archive/README.md): retention without premature archival.

The registry and each track's metadata describe the same state. Plans record
task-level progress. A completed setup track means the project context is ready;
it does not advance any runtime or research capability.
