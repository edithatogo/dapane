# MCHS repository migration execution plan

Status: in_progress

## P1 — Plan and inventory

- [x] P1.1 Record the owner decision, inspect both live repositories and reserve the optional provider boundary.
- [x] P1.2 Freeze complete source-path, issue, release, branch and dependency inventories with exact identities and dispositions. See the source manifest and inventory directory.
- [~] P1.3 Preserve source/component licences and verify external artifact restoration. Release recovery passed; native rights and durable public source recovery remain open.

## P2 — Execute the receiving migration

- [x] P2.1 Import maintained source, tests, bindings, docs and historical plans under `providers/mchs/`; preserve public names and notices. All 1,739 receiving files are covered by the import ledger.
- [~] P2.2 Repair relocation/installed-package defects and migrate active dependencies. Scorer/CLI/source paths and Go module are corrected; historical release-download recipes remain pending public mirrors.
- [x] P2.3 Provide installed-package and synthetic compatibility verification with explicit source-data boundaries. Ten installed tests, 64 Rust tests, Go tests and 16 guard tests passed; full-suite limitations are retained.
- [~] P2.4 Wire the imported provider into Dapane CI and verify the actual candidate; integrate through the protected PR workflow. Dedicated workflow prepared in PR #141; current required security gate is unresolved.

## P3 — Complete operational cutover

- [~] P3.1 Establish durable history/ref and release-asset recovery and checksum-verified external source restoration. All 16 release assets recovered locally; public hosting and durable independent recovery are pending.
- [~] P3.2 Move outstanding work and maintain public documentation/download/registry routes after MCHS privacy. All 36 issues and 24 comments preserved in receiving backlog; public distribution routes remain open.
- [~] P3.3 Qualify the retained native and wrapper surfaces. Bounded Rust and Go checks passed; preserve the unqualified native Python extension and existing provider-to-Dapane follow-on as explicit scopes.
- [~] P3.4 Publish the source repository handoff notice and reconcile current ownership instructions. MCHS PR #438 opened; Dapane ADR-015 and ownership map updated.

## P4 — Retirement decision

- [ ] P4.1 Recheck donor changes, open work, active consumers, releases, required security/privacy checks and fresh-clone recovery.
- [x] P4.2 Record separate `ready_to_archive` and `ready_to_make_private` decisions with links to passing evidence and unresolved blockers. Both remain false in verification.md.
- [ ] P4.3 Tell the owner when the settings can safely change; leave both settings unchanged until that decision.

P1 and P2 are authorised for immediate execution. P3 work proceeds where access
and actual rights permit it. A named external gate does not stop unrelated work.
Do not mark a skipped, unexecuted or failing test as passing, or equate a green
documentation check with an installed numerical result.
