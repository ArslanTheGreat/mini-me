# DOUBLE-JUMP MOVE - Master's animation note, answered

**Shipped as v660 from the brief: 6 frames, 65° hips, 6° torso. This file is the record, not a job.**

Master's words: "maybe have like an animation for it too idk maybe roblox has one alrd".

**Answer first: no, Roblox does not ship a double-jump or air-jump clip.** The default `Animate`
script and Roblox's animation catalog have one jump clip and one fall loop (`idle`, `walk`, `run`,
`jump`, `fall`, `climb`, `swim`); there is no second-jump slot or clip. This place already uses
the stock R15 jump `507765000` and fall `507767968` (`LocomotionSet.IDS`). The Creator Store has
community jump/double-jump assets, but none is Roblox-shipped and each needs a new animation asset.
So with no upload, yes: a short scripted body rotation on the rig's root/hip joint is the only
free route over the existing jump/fall clips.

## Cheapest move: one-hip tuck, 6 frames

- **Joint:** use the rig's hip joint - `HumanoidRootPart.RootJoint` on R6, `LowerTorso.Root` on
  the stock R15 rig this repo reads (`MovePose.luau:301`). Add it to the existing `MovePose` bind;
  no second joint writer and no new animation loader.
- **Move:** a forward tuck in pitch, not a full spin. The body pitches 0 -> 65 degrees -> 0 on X
  over 0.2 s (6 frames at 30 fps), peak at frame 3. A 360-degree spin or flip is bigger, reads as
  a blur, and fights the fall pose; the tuck reads in one glance.
- **Frames:** frame 0: 0 degrees; frame 3: 65 degrees; frame 6: 0 degrees. Drive it by time
  `t = clamp(elapsed / 0.2, 0, 1)` and angle `65 * sin(pi * t)`, so both ends are exactly zero.
  Compose it with the normal hip lean/bank: `CFrame.Angles(lean + rad(tuck), 0, bank)`.
- **Start:** on the air jump only (`HG_Jumps == 2`, the second `Jumping`/`Freefall` jump). It
  overlays the stock jump/fall clip; `LocomotionSet.ORDER`, the clip loader and clip ids do not
  change.
- **No camera:** the move writes no camera roll or pitch. The camera stays steady.
- **How it ends:** at `t >= 1` the offset is exactly 0 and the move stops. The next frame writes
  only the normal lean/bank, so the fall loop (`fall`, priority Movement) keeps playing with no
  second track or blend to fight it.
- **Cancel on landing mid-move:** on `Landed`/`Running` or when `humanoid.FloorMaterial ~= Air`,
  clear the tuck to 0 and stop at once. Do not ease it out over the landing; the next frame must
  show the clean fall/land pose with no leftover tilt. Also clear it on respawn/character removal.
- **Proof:** one Play frame at the tuck peak shows `HG_Jumps == 2` and hip pitch near 65 degrees;
  one frame after landing shows hip pitch back to the normal pose. No new asset id.
