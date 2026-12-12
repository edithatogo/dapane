# Migration verification and retirement receipt

Initial inspection: 12 December 2026.

| Check | Observation |
| --- | --- |
| MCHS source | `269d6441bcf45d516cf7c76e12066ce068f6900f`, public, unarchived |
| Dapane baseline | `d291ef20e48938692ef0712df04d8d69211e16a4`, public, unarchived |
| Source scope | 7,765 tracked blobs plus a Conductor gitlink; raw archive contains 6,019 blobs / 1,239,253,468 bytes |
| Open donor work | No open PRs; 36 open issues at initial inspection |
| Destination protection | PR required; offline security, Conductor validation and privacy checks required; no bypass |
| Existing required security check | Baseline run 48912525744 failed; investigation required before merge |
| Source import/install/native replay | Pending; no qualification claim |

`ready_to_archive: false`

`ready_to_make_private: false`

Both decisions remain false while any required migration gate is open. This
record will be updated with actual executed commands, source identities, outcomes
and operational blockers. The donor remains the rollback source during migration.
