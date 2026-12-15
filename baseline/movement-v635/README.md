# baseline/movement-v635 - the locked movement snapshot

This folder is the snapshot for the locked movement baseline, **BETA v635** (build-chat commit
`d76e238`; earlier turn commit `4f8732d`). Master asked to be able to "go back to it or pull it
forward", so `python3 scripts/baseline.py restore --to baseline/movement-v635` copies these files
over `projects/hidden-gems-beta/src` and prints every file it replaced.

**It holds no code yet.** The build chat fills these six files from the v635 place source next.
Until all six are here, `restore` refuses and exits 1, changing nothing.

The six files it must hold, each under the same path it has in `src`:

| file | what it holds |
| --- | --- |
| `client/MovePoseRunner.luau` | the tick, the clips, the turn (`turn`, `turnAlign.RigidityEnabled`) and the lean write |
| `client/Locomotion.luau` | starts the runner, picks the clip from humanoid state, publishes `HG_MoveJump` |
| `client/PlayerMoves.luau` | walk 18, sprint 26, Shift and phone-stick sprint input |
| `client/FootDust.luau` | one pooled dust emitter; step puffs and the landing cloud capped at 8 studs |
| `shared/MovePose.luau` | the numbers and the pose: `LEAN`, `EASE`, `BEAT`, `ANGLES`, `directionOf`, `apply` |
| `shared/LocomotionSet.luau` | clip ids (walk 136400383016824, jump 507765000, fall 507767968), rates, order |

The four guarded items stay pinned in `docs/BASELINE-MOVEMENT.md`; `python3 scripts/baseline.py
verify` checks the working tree against that table, and `show` prints it with the version and commits.
