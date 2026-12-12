# MCHS repository migration execution plan

Status: in_progress

## P1 — Plan and inventory

- [x] P1.1 Record the owner decision, inspect both live repositories and reserve the optional provider boundary.
- [~] P1.2 Freeze complete source-path, issue, release, branch and dependency inventories with exact identities and dispositions.
- [ ] P1.3 Reconcile source/component licences and external artifact restoration without republishing unqualified raw archives.

## P2 — Execute the receiving migration

- [ ] P2.1 Import maintained source, tests, bindings, docs and historical plans under `providers/mchs/`; preserve public names and notices.
- [ ] P2.2 Repair relocation/installed-package defects and remove active build or module-fetch dependencies on the MCHS repository.
- [ ] P2.3 Provide installed-package and synthetic compatibility verification with explicit source-data boundaries.
- [ ] P2.4 Wire the imported provider into Dapane CI and verify the actual candidate; integrate through the protected PR workflow.

## P3 — Complete operational cutover

- [ ] P3.1 Establish durable history/ref and release-asset recovery and checksum-verified external source restoration.
- [ ] P3.2 Move outstanding work and maintain public documentation/download/registry routes after MCHS privacy.
- [ ] P3.3 Qualify native and wrapper build/install surfaces and the installed provider-to-Dapane replay.
- [ ] P3.4 Publish the source repository handoff notice and reconcile current ownership instructions.

## P4 — Retirement decision

- [ ] P4.1 Recheck donor changes, open work, active consumers, releases, required security/privacy checks and fresh-clone recovery.
- [ ] P4.2 Record separate `ready_to_archive` and `ready_to_make_private` decisions with links to passing evidence and unresolved blockers.
- [ ] P4.3 Tell the owner when the settings can safely change; leave both settings unchanged until that decision.

P1 and P2 are authorised for immediate execution. P3 work proceeds where access
and actual rights permit it. A named external gate does not stop unrelated work.
Do not mark a skipped, unexecuted or failing test as passing, or equate a green
documentation check with an installed numerical result.
