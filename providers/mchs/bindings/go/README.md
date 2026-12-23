# Go bindings

This directory contains a synthetic, non-published Go module used as a
prototype binding surface.

Its source module is now
`github.com/edithatogo/dapane/providers/mchs/bindings/go`. Existing Go consumers
should update that import prefix; the adapter types and command name are
unchanged. This relocation does not publish a module version.

The receiving release tag must be `providers/mchs/bindings/go/v0.1.0`.
Follow the [continuity procedure](../../../../docs/mchs/continuity.md#go-module-continuity)
to verify a fresh public consumer before adopting a tagged version. The old
module identity remains historical; retaining the donor privately provides
owner recovery but no public module redirect.

The module includes the unchanged [MCHS MIT notice](LICENSE). This prevents
Go's subdirectory-module packaging fallback from inserting Dapane's different
repository-root licence into the receiving module ZIP.

Scope:

- Typed spreadsheet-shaped structs
- A file interop adapter boundary
- Typed Go binding request and response envelopes
- A service adapter that posts contract envelopes to a shared calculator
  endpoint
- A small CLI that round-trips model data and can execute service-bound
  binding requests

Out of scope:

- Formula parsing
- Formula evaluation
- Spreadsheet calculation semantics
- Repo-wide build or release wiring

## Layout

- `model/`: typed data structures
- `interop/`: file adapter abstraction, JSON-backed implementation, and
  service adapter
- `cmd/mchsbind/`: CLI entrypoint

## Usage

```bash
cd providers/mchs/bindings/go
go run ./cmd/mchsbind load --path ./sample.json
go run ./cmd/mchsbind save --path ./sample.json < ./input.json
go run ./cmd/mchsbind execute --request ./service-request.json --output ./response.json
```

The `execute` command currently supports the service transport mode. It
validates the binding envelope, posts it to the configured `service_url`, and
writes the contract response without computing or mutating calculator results in
Go.
