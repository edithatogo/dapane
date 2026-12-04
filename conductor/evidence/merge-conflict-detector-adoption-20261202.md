# Merge-conflict observer adoption — 2 December 2026

## Scope and ownership

Shared-change proposal for the existing sole integrator recorded in
conductor/parallel-ownership.md. The new caller is reserved for that integrator to
consume; this proposal does not reassign shared CI or update PR #77 or any existing lane
PR.

The allowed files are `.github/workflows/merge-conflict-reconcile.yml` and this record. The target caller was absent
from the complete default-branch tree and the complete current open-PR path
inventory. Existing files and other owners' source are preserved.

## Exact source

- Repository base: `ac832ba5a42dba18413115212185b67f002c7c02`.
- Actual base tree: `175ef30d9f44419f84433549581dffd6c453c386`.
- Shared receiving revision: `815472862ddc38564816363f1d7d98a9a83306dd`.
- Selected central implementation source: `521a9fdce31ffec7995f66caf545c18e4e472024`.
- Reviewed shared-workflow Git blob: `8f05c4e0f48445c1c45da0027a9f3541a2dd49f2`.

The caller uses the canonical renderer output for `main` with an explanatory
comment on its read-only PR permission.
Both `uses` and `standards_revision` select the same immutable revision:
[shared observer](https://github.com/edithatogo/repository-standards/blob/815472862ddc38564816363f1d7d98a9a83306dd/.github/workflows/reusable-merge-conflict-reconcile.yml).
The called job has a 12-minute timeout and checks out only the selected central
repository source with persisted credentials disabled.

## Behavior and authority

PR metadata, default-branch pushes, workflow notifications, manual invocation
and the daily fallback wake this observer. It serializes runs and excludes its
own workflow notifications. The shared implementation reads repository and PR
metadata and prepares at most two bounded proposals per invocation. Its artifact
contains observations and candidate evidence.

The caller grants only `contents: read` and `pull-requests: read`. It passes no
inherited secrets and executes no PR checkout. It grants no remote branch write,
automatic merge, model execution, scientific admission or publication authority.
Private inputs and existing explicit holds remain outside this source change.

All 17 archived tracks retain their status. Numerical, installed-artifact, security and
release evidence retain their original source and scope.

## Task plan and verification

Preparation records the exact base, reviews path ownership and renders the
immutable caller. Focused workflow syntax and boundary checks are then run on
the prepared bytes, followed by the applicable repository validation. Their
actual results are retained with the candidate payload; unexecuted native gates
remain pending and are not inferred from a historical base check.

This source proposal may be published for review while central qualification is
pending. Promotion requires the selected central source and all applicable
consumer checks on the actual published head, followed by receiving-main
readback. This local record does not claim that publication or execution has
already occurred.

Rollback is a reviewed removal of this caller and its scoped adoption record.
No existing workflow, source branch, task state or scientific receipt needs to
be reset to remove the observer.

## Observed local checks

Actionlint 1.7.12 and Zizmor 1.31.1 in offline pedantic mode passed the new caller.
Sixteen negative controls rejected mutable or unknown source pins, mismatched inputs,
write permissions, inherited secrets, local execution, invalid caller timeout overrides,
weakened concurrency, missing loop guards, wrong branches, duplicate permission mappings
and altered shared timeout or checkout boundaries. The shared source was verified
against the exact provider Git blob and SHA-256 before inspecting its 12-minute bound.

The repository's `python scripts/validate_conductor.py` passed with 17 tracks, 12
requirements, 205 tasks and 1,063 local links using CPython 3.15.2. No native Rust,
wheel, numerical, release or hook result is claimed for this workflow-only proposal.
Cargo is unavailable in this environment. The existing sole integrator retains the
shared-CI change decision and protected integration; this packet is a shared-change
request and does not update any existing lane PR.
