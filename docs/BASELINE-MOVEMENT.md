# BASELINE-MOVEMENT - movement at BETA v635, locked

Master tested movement and called it perfect. Movement at **BETA v635** is the locked baseline.
**Do not change movement code unless Master asks in his own words.**

Both commits are in the build chat and not on GitHub, so each keeps `-` in `docs/SAVE-ACKS.md`:

| version | build-chat commit | what it did |
| --- | --- | --- |
| v634 | `4f8732d` | the earlier turn commit: `turnAlign.RigidityEnabled = true`, the turn is engine-rigid on the root |
| v635 | `d76e238` | the backward-walk fix in `client/MovePoseRunner.luau`: the turn now measures input against camera forward, and `walkReverse` plays `WalkAnim` at -1.24 on backward input |

## The behaviour, from the build chat's proof

| input | target yaw | clip |
| --- | --- | --- |
| W | turns toward the input, camera forward at 0° | `WalkAnim`, forward, rate 1.125 (18/16, the repo's `LocomotionSet.RATE.walk`) |
| S | stays on 0°, the camera's facing - no 180° spin | `WalkAnim` reversed, rate -1.24 (`walkReverse`) |
| A / D | stays on 0°, the camera's facing; sidestep, lean at most 10° | `WalkAnim`, forward |
| W+A | 45° left of the camera; only forward-diagonal input turns the body | `WalkAnim`, forward |

The rest of the lock: walk 18, sprint 26, rigid turn on the root, foot dust, grass footstep. The
build chat's proof stills and numbers are in that chat; this table holds what its v634 and v635
messages record, and the 45° comes from `MovePose.DIRECTIONS.forwardLeft` here.

## What breaks the lock

A change to any of these four breaks the lock: **`MovePoseRunner.turn`**, **`walkReverse`**,
**`turnAlign.RigidityEnabled`**, or **the walk clip id**. `scripts/test/test_backward_walk.py`
reads the code only and fails when the guarded text of any one of them no longer matches the
hash below, saying which one changed and that the note changes only when Master asks.

| guarded item | sha256-12 of the guarded text |
| --- | --- |
| turn | `f9fd27569f48` |
| walkReverse | `5ad38304b535` |
| turnAlign.RigidityEnabled | `5ad38304b535` |
| walk clip id | `5681e6583765` |

The repo's `MovePoseRunner.luau` is older than v635: it has no `walkReverse` and no `turnAlign`
yet, so those two rows hash the word `absent` and share one hash. If the build chat's v635 code
is ever pushed here, the test goes red on those two rows. That red is the signal to put the
v635 code in this note, with Master's word.
