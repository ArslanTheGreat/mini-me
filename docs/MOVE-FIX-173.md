# Why the body never stood still, and why the run folded inward - pass 173

The owner's two faults, the read that proved each, and the change.

## 1. "Always in a running pose even at rest"

Read in Play, standing still, before the fix:

    state Enum.HumanoidStateType.Running speed 0.04
    tracks: HG_idle (id rbxassetid://656117400) w=1.00 speed=1.00 pri=Idle len=2.05
    HG_PoseLean=4 HG_PoseSpeed=0

So the idle track WAS playing, at full weight, on the Idle priority. The fault was the **clip and the lean**, not a
stuck run loop and not a missing idle branch:

- `LocomotionSet.IDS.idle` was the Ninja pack's idle, **656117400**. That clip is a **combat-ready stance**: knees
  bent, arms up and forward. It reads as a run pose held still. Changed to **507766388**, the stock R15 idle: arms
  down, body straight, feet flat.
- `MovePose` wrote a **4 degree forward lean at rest** (`HG_PoseLean=4` with `HG_PoseSpeed=0`), so even a correct
  idle had a lean added to it. The lean, the sprint beat and the direction's pitch now multiply by the move amount:
  a standing body is upright and the clip owns everything.

## 2. "Folded inward while running, not upright"

Read from `MovePose.apply`, three faults in one block:

1. **The waist was written with the direction yaw.** `outYaw` is the facing (0 to 180 degrees). Writing it on the
   Waist twisted the whole chest by up to a half turn. The root owns the facing; the waist keeps only the small twist.
2. **The bank shared the lean's axis.** Lean is X, bank is Z, twist is Y. One axis each, in that order.
3. **The shoulders were written on Z.** On an R15 rig the arm swings **forward and back on X**; Z rolls the arm
   across the chest, which is exactly the fold the owner saw. The shoulders now take `MovePose.SWING` = 18 degrees on
   X, opposite each other, scaled by the stride, and the open angle is clamped to 6 degrees of roll.

The body now stands near vertical with a lean of a few degrees, which is what a real run does. The elbows are bent by
the clip, not by this file.

## Read after the fix, while sprinting

    lean=1.7 waist=-8.3 speed=15   (still accelerating toward 26)

The waist number is the direction's own small twist, not the facing. The lean is on its way to 8 at full sprint.

## Still not matching his clip

- No 30 fps capture: the tunnel gives one still per 1.35 s, so this pass has pictures, not a moving clip.
- The arms and legs are not locked in antiphase: the clip plays its own cadence and this file only adds 18 degrees on
  top of it. His stride sheet shows the arms crossing the leg line exactly; ours will drift against it.
- The elbows are below 90 degrees in the stock clips; his run holds them near 90.
