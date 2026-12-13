# The movement pose: angles per direction, lean per speed

The owner's clips show 8-direction movement, a body that turns and eases, a small torso bank into a strafe, a
lean in a sprint, and a beat on the sprint's start and stop. `Shared/MovePose` holds those numbers and computes
one pose per frame. It plays no clip and owns no legs: `Shared/LocomotionSet` keeps idle, walk, run, jump and
fall exactly as they are, walk 18 and sprint 26 stay as they are, third person, no first-person zoom.
**No new assets.** Nothing here needs a clip, an id or an upload.

## What the module does in one frame

1. **Facing.** The nearest of the 8 directions to the move vector, and the body turns toward it the short way.
2. **Sprint.** The sprint amount eases in or out, and a beat runs for 0.25 s in either direction.
3. **Speed.** The pose's own speed eases toward the real speed, and that speed sets the lean.
4. **Angles.** The four torso angles ease toward the numbers for the direction.
5. **Write.** One CFrame per joint, through one function.

## The 8 directions

Yaw is where the body ends up, in degrees: 0 is straight forward, positive turns to the character's left. The
four diagonals sit exactly between their neighbours.

| direction | yaw | lean | bank | waist twist | arms open | stride kept |
| --- | --- | --- | --- | --- | --- | --- |
| forward | 0 | +4 | 0 | 0 | 0 | 1.00 |
| forwardLeft | +45 | +4 | +4 | +6 | 6 | 0.95 |
| left | +90 | +2 | +8 | +10 | 12 | 0.85 |
| backLeft | +135 | -3 | +4 | +6 | 8 | 0.80 |
| back | 180 | -4 | 0 | 0 | 4 | 0.75 |
| backRight | -135 | -3 | -4 | -6 | 8 | 0.80 |
| right | -90 | +2 | -8 | -10 | 12 | 0.85 |
| forwardRight | -45 | +4 | -4 | -6 | 6 | 0.95 |

Degrees are small on purpose: the biggest number in the table is the 12 degrees of arm open in a strafe. Lean is
positive tipping forward, bank is positive rolling toward the character's left, waist is positive turning the
chest to the left.

## Lean per speed

| speed (studs/s) | lean added (degrees) |
| --- | --- |
| 18 (walk) and below | 0 |
| 20 | 1.6 |
| 22 | 4.0 |
| 24 | 6.4 |
| 26 (sprint) and above | 8 |

## The sprint beat

On the first stride of a sprint the torso leans in **3 degrees** more, and on the stop it settles **2 degrees
past** the walk pose. Each beat lasts **0.25 s** and fades to nothing over that time, so it is a beat and not a
permanent angle.

## The ease times

Each eased value covers 90% of the way to its target in this many seconds. The stock humanoid snaps its facing in
one frame; these are the times that make a turn read as a movement.

| what | 90% in |
| --- | --- |
| facing (yaw) | 0.18 s |
| the pose's speed | 0.14 s |
| each angle | 0.10 s |
| the sprint amount | 0.20 s |
| the sprint beat | 0.25 s |

The formula is the same everywhere: `alpha = 1 - 0.1 ^ (dt / seconds)`, and `value = value + (target - value) *
alpha`. It gives the same result for one 0.1 s frame as for ten 0.01 s frames, to within a rounding error, and it
never overshoots.

## The one function the studio chat calls

```lua
local MovePose = require(ReplicatedStorage.Shared.MovePose)
local joints = MovePose.bind(character)          -- once, when the character spawns
local state = MovePose.newState()                -- once
-- every frame:
MovePose.step(state, { moveX = move.X, moveZ = move.Z, speed = velocity.Magnitude, sprint = sprinting }, dt)
MovePose.apply(joints, state)                    -- the pose reaches the rig here
```

`MovePose.apply(joints, state)` is the call. It makes one CFrame per joint and hands each to `MovePose.write`.

## The seam

`MovePose.write(joint, target)` is the only place a joint is touched, and it takes both kinds an R15 character
spawns with:

- a **Motor6D** carries its rest offset in `C0` and `C1`;
- an **AnimationConstraint** carries it in `Attachment0` and `Attachment1`.

`MovePose.restOf(joint)` reads whichever the joint has, so a caller that needs the rest pose does not test the
class itself. The studio chat replaces the body of `MovePose.write` with its proven write. Nothing else changes:
`apply` still makes the same CFrames and still calls `MovePose.write`.

## What cannot move this rig (measured in Play, 13 Dec 2026, BETA v423)

The rig spawns with `AnimationConstraint` joints. Five routes were measured on the waist, and one on the root
joint. The number is the head's movement, in studs, not the joint's angle: a 6 degree tilt of the whole upper body
should move the head about 0.3 studs.

| route | what was written | head moved |
| --- | --- | --- |
| `AnimationConstraint.Transform` on `Waist` | 30 degree yaw, every frame | 0.02 (no move) |
| a `Motor6D` beside `Waist`, constraint disabled, `C0/C1` in world form | 30 degree yaw | +3.2 degrees of 30 |
| the same `Motor6D`, `C0/C1` in part-local form | 30 degree yaw | no move |
| the same `Motor6D`, the `Waist` constraint destroyed first | 30 degree yaw | no move |
| `IKControl` `LowerTorso -> UpperTorso`, Type `Transform` | 30 degree yaw | 0.03, no turn |
| `IKControl` `HumanoidRootPart -> LowerTorso`, Type `Transform` | 6 degrees forward and 6 to the side, then 8 forward | **0.019**, then **0.035** |

For contrast, `IKControl` on the arm chain `RightUpperArm -> RightLowerArm -> RightHand` moved the hand 3.09 studs
and turned the upper arm 93.7 degrees. IK moves a limb chain; it does not tilt the body on this rig.

The route that is left is an uploaded animation on the `Animator`, written to the same joints the clips already
use. The lean is therefore not in this pass: the movement ships with the facing, the shoulder open on the left
arm and the pose numbers, and the picture of a lean at 26 studs/s is owed until that animation exists.

## What the tests prove, and what they do not

`scripts/test/test_move_pose.py` reads this module's tables and re-applies the formulas stated above. It runs with
no Studio and no playtest:

- every one of the 8 directions has its own row, its yaw matches the direction list, and each diagonal is exactly
  halfway between its two neighbours;
- the bank is small (8 degrees at most), the shape is not a cartoon;
- the ease reaches 90% in its stated time, is monotone, never overshoots, and gives the same answer for one long
  frame as for many short ones;
- the turn takes the short way round, including across the 180 degree seam;
- the lean is 0 at the walk, 8 at the sprint, and 4 at the halfway speed;
- the sprint beat leans in and settles out, and fades to nothing;
- the seam handles both joint kinds.

They do **not** prove the pose looks right on screen. That needs the studio chat's write and a picture of the
character strafing, sprinting and stopping, which is theirs to take.
