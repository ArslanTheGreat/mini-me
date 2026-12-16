# Foot IK on stairs (pass 162)

Step 3 of the owner's order. Offline: the code and the maths only. Nothing is wired into a client and the place was
not touched.

## The mover

`IKControl`, Type `Transform`, **one control per chain** - the same shape as `PickaxeIK`, which is the one mover the
pass 157, 158 and 160 measurements proved on this rig. Pass 157 and 158 found that the `AnimationConstraint` joints
refuse `C0`/`C1`/`Part0`/`Part1` writes, a `Transform` write is not kept, and a `Motor6D` beside it moved a limb 0.01
studs. IKControl works on both joint kinds, so it still works after the February 2027 migration.

Two chains, one control each:

| leg | chain root | end effector | chain |
| --- | --- | --- | --- |
| left | `Torso` | `Left Leg` | `Torso` -> `Left Leg` through the R6 `Left Hip` Motor6D |
| right | `Torso` | `Right Leg` | `Torso` -> `Right Leg` through the R6 `Right Hip` Motor6D |

R6 rebuild audit round 2: `FootIK` is R6-only and refuses a non-R6 Humanoid (`RigType ~= Enum.HumanoidRigType.R6`).
The legacy R15 leg names and `HGFootIK` (which wrote hip `C0`/`C1` directly) are retired; `HGFootIK` now has no
frame loop and writes no joint. Repo-desk check (`e2ba773`, 2026-12-16): `HGFootIK.luau` is an 8-line print/return
with no loop and no joint write, and its old `HGFootIK.luau:89` leftover is cleared from `docs/R6-ACCEPTANCE.md`;
`FootIK` remains unwired until the PC Play check.

Each control has one invisible anchored target part and one `Attachment` on it. The target is the only thing the pass
moves.

## The numbers

| number | value | why |
| --- | --- | --- |
| ray length | **6.0 studs** | cast from the hip, through the foot, so it still reaches the tread when the foot is high on a step |
| tolerance | **0.05 studs** | inside this the ground counts as flat and **nothing is written** |
| step up | **1.20 studs** | the highest rise a foot will take. The mine mouth's rises are **1.00** and **1.14**, so 1.14 clears by 0.06 |
| step down | **0.80 studs** | the deepest drop a foot follows. Past it the foot waits and the body comes down |
| sole | **0.15 studs** fallback | the real sole is measured from each foot part at start (`foot.Size.Y * 0.5`), so the sole - not the ankle - meets the tread |
| fade | **0.12 s** | the weight ramps in and out over this, so a step eases instead of snapping |

Two stair rises tested: **1.00** and **1.14** studs (the mine mouth's two rises), held in the file as
`FootIK.STAIR_RISES`.

## What one frame does

1. Cast a ray straight down under the foot from the hip's height, 6.0 studs, with the character's own parts excluded.
2. `FootIK.plan(restY, groundY, sole)` returns `delta`, or `nil` with a reason (`no ground`, `flat`, `too high`,
   `too low`).
3. Where there is a delta, the target goes to `Vector3.new(foot.X, foot.Y + delta, foot.Z)`: **only the height
   moves**, so the foot keeps the animation's sideways place and does not slide along the tread.
4. The weight ramps to 1 over 0.12 s. With no delta the weight ramps to 0 and the control switches off.
5. On flat ground with the weight already 0, the frame returns before it writes anything. That is the zero cost.

**The hips never move.** The pass does not set `Humanoid.HipHeight`, does not touch the root, and does not raise the
character. If the ground is out of reach, the foot stays as the animation leaves it: no stretched leg.

## Numbers on the fake stair

| case | foot centre now | ground | delta | target |
| --- | --- | --- | --- | --- |
| flat | 3.15 | 3.00 | none (`flat`) | nothing written |
| rise 1.00 | 3.15 | 4.00 | +1.00 | 4.15 |
| rise 1.14 | 3.15 | 4.14 | +1.14 | 4.29 |
| step down 0.60 | 3.15 | 2.40 | -0.60 | 2.55 |
| out of reach | 3.15 | 5.00 | none (`too high`) | nothing written |
| no ground | 3.15 | nil | none (`no ground`) | nothing written |

On the R6 rig each leg part measures 1 X, 2 Y, 1 Z studs, so the measured sole is 1.0; the 0.15 fallback stays only as a default constant.

## The one call

```lua
local FootIK = require(game:GetService("StarterPlayer").StarterPlayerScripts.BetaClient.FootIK)
FootIK.start(character)   -- on, per character
FootIK.stop(character)    -- off, and leaves no target, attachment, control or connection behind
```

Not wired in yet. `FootIK.start(character)` is the one function the studio chat calls to turn foot planting on.

## Tests

`scripts/test/test_foot_ik.py` - 8 tests, no engine, no place. They mirror `FootIK.plan` and `FootIK.targetFor`, read
the six constants out of the Luau file so a change there breaks them, and compute the target for the fake stair: flat
ground, a 1.00 rise, a 1.14 rise, a step down, ground out of reach, and the flat-ground zero-write case.

Round 5 audit (2026-12-16 04:16 UTC): `FootIK.start` refuses a dead Humanoid, the heartbeat calls `FootIK.stop` on `Health <= 0` before stepping, and fade-out follows the animated foot instead of holding the old step target. No Studio or Play proof here.
Round 9 audit (2026-12-16 04:56 UTC): the ray now goes straight down under the foot, not from the hip through the foot, so slopes and stair treads are sampled at the foot's own X/Z. No Studio or Play proof here.

Round 12 audit (2026-12-16 05:20 UTC): a planted foot stays planted when the next frame reads the IK-adjusted foot and plan calls it flat; the latch releases when the body is airborne, dead, or the ground is out of reach. No Studio or Play proof here.

