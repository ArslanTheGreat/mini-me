# baseline/movement-v794 - the locked movement snapshot

This folder is the snapshot for the new locked movement baseline, **BETA v794** (cloud place
`102583151469622`, saved 2026-12-17). Master made the v794 movement the new baseline and it supersedes
movement file changes in audit passes 17-23.

`python3 scripts/baseline.py restore --to baseline/movement-v794` copies these six files over
`projects/hidden-gems-beta/src` and prints every file it replaced. All six files are present here and
byte-identical to the v794 source in `projects/hidden-gems-beta/src` and the map copies.

| file | what it holds |
| --- | --- |
| `client/MovePoseRunner.luau` | the tick, the clips, the turn (`turn`, `turnAlign.RigidityEnabled`) and the lean write |
| `client/Locomotion.luau` | starts the runner, picks the clip from humanoid state, publishes `HG_MoveJump` |
| `client/PlayerMoves.luau` | walk 18, sprint 26, Shift and phone-stick sprint input |
| `client/FootDust.luau` | one pooled dust emitter; step puffs and the landing cloud capped at 8 studs |
| `shared/MovePose.luau` | the numbers and the pose in v794: `LEAN`, `EASE`, `BEAT`, `ANGLES`, `directionOf`, `apply` |
| `shared/LocomotionSet.luau` | clip ids (walk 136400383016824, jump 507765000, fall 507767968), rates, order |

The four guarded items stay pinned in `docs/BASELINE-MOVEMENT.md`; `python3 scripts/baseline.py
verify` checks the working tree against that table, and `show` prints it with the version and commits.
`baseline/movement-v635` remains as the earlier unfilled snapshot record.
