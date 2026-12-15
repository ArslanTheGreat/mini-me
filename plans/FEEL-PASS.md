# FEEL-PASS - the three differences in Master's new clips, in one pass

| STATUS | detail |
| --- | --- |
| **Partly buildable against this repo as it stands; resolve the gaps against the place** | Line check 2026-12-15: `MovePose.luau` 39, 64-73, 79, 83, 87, 204-215 and 344-361 match this repo; `PlayerMoves.apply` and `press` moved here to 35-41 and 43-48, the phone stick check to 81-100 (edge test 88-98), and `MovePoseRunner.easeFov` starts at 295. The build chat must resolve against the place: `MovePoseRunner.turn`, `walkReverse` and `turnAlign.RigidityEnabled` are **absent** in this repo (v634/v635 are build-chat only), and `client/MoveFeel.luau` is new. Line numbers below are left as written: the place is the truth, the repo is behind. |

Master sent four movement clips and said the movement "has a completely different feel". The contact
sheet of the sprint clip lists what his eye caught: "Leaning animation", "No backward sprinting",
"Slight forward lean", "sprint start effect 0.25s", "Natural foot planting". Scope: these three only.

Everything is the build chat's work; line numbers are this repo's copy (`shared/MovePose.luau`,
`client/MovePoseRunner.luau`, `client/PlayerMoves.luau`). This is Master's ask, so when the pass is
saved, `docs/BASELINE-MOVEMENT.md` is updated in the same push - nothing here touches
`MovePoseRunner.turn`'s yaw choice, `walkReverse`, `turnAlign.RigidityEnabled` or the walk clip id.

## 1. Lean

- **What tilts:** the body tilts at the hip joint, as it already does (`MovePose.apply`,
  `shared/MovePose.luau:344-350`: hip X = lean, Z = bank; neck counter at `357-361`). Add the camera
  roll as a new small module `client/MoveFeel.luau` (see the guard note below). Do NOT tilt the root
  via an `HG_Turn` attribute: the rigid turn on the root is the locked baseline.
- **Degrees into travel (pitch, hip X):** walk 5, run 12, sprint 26. Today's numbers
  (`MovePose.luau:79`) are walk 0, run 9, sprint 32; the owner's earlier close read was 30-35 at
  sprint, and the clip reads as a "slight" lean, so 26 keeps most of it and lets the camera do more.
- **Degrees into a turn (bank, hip Z):** today `ANGLES` rows 66-72 carry 4 on diagonals and 8 on
  strafes (`MovePose.luau:64-73`). Add a turn term on top: 6 at walk, 9 at sprint, pointing into the
  turn, from the turn rate `math.abs(MovePose.shortest(state.yaw, targetYaw))` clamped to 12; speed
  and turn bank add, hip Z clamped to 14.
- **Camera lean:** roll only, max 3 degrees at walk and 5 at sprint, into the same turn and a 1.5
  degree travel roll, in `client/MoveFeel.luau`; `workspace.CurrentCamera.CFrame * CFrame.Angles(0, 0, rad(roll))`
  only for the local player. Keep the existing FOV block (`MovePoseRunner.easeFov`, `~296-310`) as is.
- **Ease:** in over 0.18 s, out over 0.30 s, so a turn leans in faster than it settles back; replace
  `EASE.pose = 0.10` (`MovePose.luau:39`) with `{ in = 0.18, out = 0.30 }`. Ease on the hip is applied
  every frame; do not change `EASE.turn` (0.18), which is the yaw, not the lean.
- **Proof frame:** one side frame at walk 18 (`HG_PoseLean` reads 5.0), one at sprint 26 (reads 26.0),
  one mid-turn (reads bank and camera roll) with the attribute values printed on the board.

## 2. Sprint start

- **Where:** `client/PlayerMoves.luau` `apply` (`38-44`) and `press` (`46-50`); the lean beat already
  exists in `MovePose.BEAT` (`shared/MovePose.luau:87`) and `MovePose.step` (`204-215`).
- **Burst:** on the rising edge of sprint (sprinting false -> true): `WalkSpeed` 26 -> 29 for the first
  0.25 s, eased back to 26 (`ease` 0.25 s), and the forward lean beat `BEAT.start` 3 -> 9, decaying to
  0 over 0.25 s (it is already a decaying beat, only the size changes). The FOV widens 70 -> 78 over
  0.4 s today (`MovePose.luau:83`); add a +2 degree kick over the same 0.25 s on top.
- **No backward sprint:** in `apply`, sprint holds only if the stick is not pointing back:
  `humanoid.MoveDirection:Dot(camera.CFrame.LookVector) > -0.2`; otherwise walk 18 and `HG_Sprint`
  false. Same check in the phone stick trigger (`85-97`). This is a sprint condition, not the turn's
  yaw: `MovePoseRunner.turn` and `MovePose.directionOf` are not edited.
- **Proof frame:** one at 0.10 s after the sprint press (frame shows the extra lean and
  `HG_MoveWalkSpeed == 29`), one at 0.30 s (`HG_MoveWalkSpeed == 26`, lean settled); one with the
  stick pulled back (`HG_MoveWalkSpeed == 18`, `HG_Sprint == false`).

## 3. Stair and slope feet

- **Honest answer:** on R6 with no knees and no ankles the feet cannot plant. Each leg is one rigid
  block on one hip joint: a per-foot hip offset swings the whole leg and drives the foot into the step
  edge, and there is no ankle to keep the sole flat. The clips' "Natural foot planting" cannot look
  right on this rig.
- **Cheapest that helps:** a small root lift on each step rise, as a vertical offset on the existing
  hip joint write (`MovePose.apply`, `shared/MovePose.luau:346-350`):
  `CFrame.new(0, lift, 0) * CFrame.Angles(lean, 0, bank)`. Trigger: raycast down from
  `root.Position + moveUnit * 1.1` (max 1.2 studs ahead); if the hit floor is 0.15 to 0.6 studs higher
  than the floor under the root, lift +0.18 studs, ease up 0.08 s, back down 0.12 s. Slopes: no lift,
  no tilt - the flat feet already float there and R6 cannot fix it.
- **On a phone:** 0.18 studs is one to two pixels at a typical third-person distance. It hides the
  foot clipping into the step edge and adds a slight bounce; it does not read as a foot plant. Say so.
- **Proof frame:** one frame on a stair edge with `HG_StepLift` printed (0.18), one on a slope (0.00).

## What could break the locked walk

- **`scripts/test/test_backward_walk.py` pins the text of four items.** Its `turn` fingerprint hashes
  every non-comment line in `shared/MovePose.luau` and `client/MovePoseRunner.luau` that matches
  `turnToward`, `directionOf`, `atan2`, `EASE.turn`, `turn =`, `MovePoseRunner.turn` or
  `MoveDirection`. Do not add `MoveDirection` or `turn =` to either file: get the move vector from
  `state`/`humanoid.MoveDirection` inside the new `client/MoveFeel.luau` or reuse the existing `move`
  local, and put the camera in `MoveFeel`. If the fingerprint changes, the test fails until
  `docs/BASELINE-MOVEMENT.md` is updated - which is the signal, not a thing to work around.
- **No new loader and no new `WalkSpeed` writer** (`test_one_play_driver.py`): the burst stays inside
  `PlayerMoves.apply`, and no file loads a clip.
- **Sprint 26 / walk 18 stay the settled speeds**; the 29 is a 0.25 s burst that returns to 26.
- **Step lift must not write `Anchored` or the root CFrame**, or `test_backward_walk` and the turn fix both
  feel it.
