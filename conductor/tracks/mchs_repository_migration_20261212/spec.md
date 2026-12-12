# MCHS repository migration specification

## Decision and baseline

Owner instruction: 12 December 2026. Source: `edithatogo/mchs`, default branch
`master`, commit `269d6441bcf45d516cf7c76e12066ce068f6900f`. Destination:
`edithatogo/dapane`, initial main `d291ef20e48938692ef0712df04d8d69211e16a4`.
Requirements: RQ-04, RQ-05 and RQ-12.

MCHS becomes an optional provider maintained under `providers/mchs/`. The
Dapane numerical core and MCHS classification/funding equations remain separate.
Preserve `nwau_py`, `funding-calculator`, `mchs-mcp`, `mchs-mcp-http`, Rust crate
names, versioned contracts, fixtures and existing wrapper entry points. Moving
source does not qualify additional calculators, pricing years, platforms or
clinical applications. Weighted activity never becomes invented resource use.

## Scope

1. Inventory every tracked source path, its identity and its disposition. Import
   maintained code, tests, contracts, documentation, historical plans and notices.
   Preserve component licences; Dapane's root licence does not relicense imports.
2. Keep bulky raw source archives outside ordinary Git, following MCHS ADR 0001.
   Preserve checksums and restore instructions. Do not silently classify publicly
   accessible third-party sources as cleared for redistribution.
3. Build the imported Python provider from Dapane, install it outside the source
   checkout and verify retained interfaces and independent synthetic cases.
   Preserve native/wrapper qualification separately.
4. Add explicit Dapane CI for the imported provider; preserve existing security,
   privacy, release and exact-arithmetic gates. Historical donor workflows under
   the provider directory are inert evidence, not activated publication jobs.
5. Carry forward outstanding issues, releases, asset identities, public download
   routes and rollback/provenance records. Record residual dependencies explicitly.

## Retirement acceptance

Source-only copying is insufficient. Before recommending privacy and archival,
the reviewed import must be merged, required hosted checks must pass, a fresh
Dapane-only install must work, necessary source artifacts must have a verified
restore route, open work must have a destination, published downloads and docs
must remain available, and repository history/release recovery must be verified.
Registry identities and consumers that still fetch MCHS must be migrated or
explicitly retained through a working compatibility route. Final readback must
check for donor changes since the pinned baseline.

## Rollback

Keep MCHS public and writable while qualification is incomplete. Do not delete
branches, tags, releases, issues or raw assets. Retain the original donor SHA
and preserve all changed-source digests in the import manifest. A Dapane revert
must not remove or rewrite the donor. Privacy and archival are separate owner
actions after the readiness receipt; this task does not change either setting.
