# BASELINE-MOVEMENT - movement at BETA v794, locked

Master ordered a COMPLETE restore of saved BETA v794 as the new repo baseline on 2026-12-17. All v794
BETA scripts now replace later BETA script changes in `projects/hidden-gems-beta/src` and the map copies
(movement, pickaxe, mining, NPC, lighting, HUD, map and UI scripts). Scripts added after v794 were removed
from BETA src; Boofy place-only files and HL/LM-specific map copies stay untouched. GitHub history keeps the
old commits. For movement, v794 is the locked baseline and supersedes passes 17-23. Movement at **BETA v794** is the
locked baseline. **Do not change movement code unless Master asks in his own words.**

v794 is saved BETA place `102583151469622`, version 794. The exact v794 movement scripts are copied into
`projects/hidden-gems-beta/src` and the byte-identical map copies. `baseline/movement-v794` holds the
six-file snapshot (`python3 scripts/baseline.py restore --to baseline/movement-v794`). Master's call
supersedes movement file changes in audit passes 17-23; all non-movement work (NPC pass 1, lighting pass 2,
pickaxe pass 16, map passes, Dream-keeper phone UI) stays in place.

| version | commit / source | what it did |
| --- | --- | --- |
| v634 | `4f8732d` | the earlier build-chat turn commit: `turnAlign.RigidityEnabled = true`, the turn is engine-rigid on the root |
| v635 | `d76e238` | the build-chat backward-walk fix in `client/MovePoseRunner.luau`: the turn measures input against camera forward, and `walkReverse` plays `WalkAnim` at -1.24 on backward input |
| v794 | place `102583151469622` | exact saved v794 movement restored as the new repo baseline on 2026-12-17; supersedes passes 17-23 movement file changes |

## The behaviour, from the build chat's proof

| input | target yaw | clip |
| --- | --- | --- |
| W | turns toward the input, camera forward at 0° | `WalkAnim`, forward, rate 1.125 (18/16, the repo's `LocomotionSet.RATE.walk`) |
| S | stays on 0°, the camera's facing - no 180° spin | `WalkAnim` reversed, rate -1.24 (`walkReverse`) |
| A / D | stays on 0°, the camera's facing; sidestep, lean at most 10° | `WalkAnim`, forward |
| W+A | 45° left of the camera; only forward-diagonal input turns the body | `WalkAnim`, forward |

The rest of the lock: walk 18, sprint 26, rigid turn on the root, foot dust, grass footstep. The
build chat's proof stills and numbers are in that chat; this table holds what its v634 and v635
messages record, and the 45° comes from `MovePose.DIRECTIONS.forwardLeft` here. The exact v794
scripts keep the same four guarded items and hashes below.

## What breaks the lock

A change to any of these four breaks the lock: **`MovePoseRunner.turn`**, **`walkReverse`**,
**`turnAlign.RigidityEnabled`**, or **the walk clip id**. `scripts/test/test_backward_walk.py`
reads the code only and fails when the guarded text of any one of them no longer matches the
hash below, saying which one changed and that the note changes only when Master asks.

| guarded item | sha256-12 of the guarded text |
| --- | --- |
| turn | `d37b8814caf6` |
| walkReverse | `c1915e379040` |
| turnAlign.RigidityEnabled | `17ab552d0fdd` |
| walk clip id | `5681e6583765` |

The v794 source in `projects/hidden-gems-beta/src` and `baseline/movement-v794` matches all four rows.
