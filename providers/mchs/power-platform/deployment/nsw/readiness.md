# NSW Power Platform Deployment Readiness

## Status

Authenticated to NSW tenant and target `dylan` environment; deployment remains blocked pending managed solution pack/import, solution checker output, connection-reference configuration, and app/flow smoke evidence.

## Required Inputs

- NSW tenant ID or approved tenant alias.
- Power Platform environment URL and environment ID.
- Account or service principal with solution import permissions.
- DLP policy confirmation for the custom connector.
- Service boundary base URL and authentication configuration.

## Deployment Command

```bash
./scripts/power-platform-alm.sh validate
./scripts/power-platform-alm.sh pack-managed
./scripts/power-platform-alm.sh checker
./scripts/power-platform-alm.sh import-managed
```

## Claim Boundary

Do not claim NSW deployment until this file is replaced or supplemented with
actual `pac auth list`, solution import, publish, connector connection, app
open, flow smoke, and environment-specific evidence.


## Authenticated Target Evidence

- Azure CLI user: `<redacted-nsw-operator-email>`
- Tenant: `NSW Health Department` (`a627c869-322d-5e3d-b1cc-b8c588d30969`)
- PAC profile: `historical-redacted-profile`
- Environment: `Historical environment (identifiers redacted)`
- Environment ID: `226c0c27-1370-5659-820f-d5f7b54ca1ce`
- Environment URL: `https://historical-tenant-17.invalid/`
- Unique name: `historical-redacted-organization-18`

## Tooling Note

The default `pac` wrapper at `/Users/doughnut/.local/pac-cli/pac` crashes in
MSAL broker initialization on this machine. Use the stable PAC shim first in
`PATH` for deployment work:

```bash
PATH="/tmp/mchs-tools:$PATH" ./scripts/bootstrap-power-platform-alm.sh --check-auth
```

Authentication and command-surface checks pass with that shim.


## Managed Import Evidence - 2026-05-20

- Managed solution import: complete.
- Solution unique name: `mchs_alm_orchestration`.
- Version: `0.2.2.0`.
- Managed: `True`.
- Solution Checker correlation ID: `3426f426-cdc1-5a9c-a21a-c5144756ae66`.
- Solution Checker findings: critical `0`, high `0`, medium `0`, low `0`, informational `0`.
- Managed artifact SHA-256: `50bbe04a5b27907409c231f620d65b95867fbcb65912e9282d3b09c168528efa`.
- Import verification: `pac solution list` shows `mchs_alm_orchestration` version `0.2.2.0` as managed in `dylan`.

## Remaining Runtime Smoke Boundary

Do not claim app or flow runtime readiness yet. The imported package establishes
the managed ALM solution shell and evidence chain. Runtime app/flow smoke remains
pending until real app/flow components are imported, connection references are
configured, and the production service boundary endpoint is reachable.

## Current Audit - 2026-06-12

- Local `pac auth list` still shows active profile `historical-redacted-profile` for the target
  NSW `dylan` environment at `https://historical-tenant-17.invalid/`.
- Live PAC refresh confirms the target environment ID
  `226c0c27-1370-5659-820f-d5f7b54ca1ce`, tenant ID
  `a627c869-322d-5e3d-b1cc-b8c588d30969`, and organization unique name
  `historical-redacted-organization-18`.
- `pac solution list` confirms the managed `mchs_alm_orchestration` solution is
  still present at version `0.2.2.0`.
- `pac connector list` confirms the MCHS Service Boundary custom connector
  definition is present with connector ID
  `90afe69e-aa62-5e82-b73c-410ea2acb5ce`.
- `pac connection list` shows live connection inventory access and generic
  platform connections, but no MCHS service-boundary custom connector
  connection.
- `pac admin dlp-policy list` shows tenant DLP policy inventory is visible, but
  the target MCHS connector policy mapping has not been identified or captured.
- GitHub repository secret audit currently shows only `NUGET_API_KEY`; the
  official Power Platform live-gate secrets `POWER_PLATFORM_ENVIRONMENT_URL`,
  `POWER_PLATFORM_APPLICATION_ID`, `POWER_PLATFORM_CLIENT_SECRET`, and
  `POWER_PLATFORM_TENANT_ID` are not configured.
- Runtime smoke remains blocked until the custom connector connection, service
  boundary endpoint, app/flow smoke runs, DLP policy mapping, monitoring export,
  and live-gate secrets are captured.

## Aggregate Preflight - 2026-06-12T12:34:19Z

`scripts/preflight_power_platform_readiness.py` was rerun and all six checks
remained blocked but contract-valid: endpoint, GitHub live gate, PAC
app/connection observations, flow smoke, DLP/monitoring, and subrepo closure.
The compact evidence record is
`power-platform/evidence/preflight-readiness-20260612.json`. No production
readiness, runtime smoke, or live tenant completion claim is made.

## Aggregate Preflight - 2026-07-03

`scripts/preflight_power_platform_readiness.py` was rerun from the repository
and the same six gates remained blocked but contract-valid: endpoint, GitHub
live gate, PAC app/connection observations, flow smoke, DLP/monitoring, and
subrepo closure. The checked-in refresh record is
`power-platform/evidence/preflight-readiness-20260703.json`. The track is not
archive-eligible until live app, connector, and flow smoke evidence plus the
remaining governance gates are captured.
