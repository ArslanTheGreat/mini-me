# JUMP-AND-CRATER - Master's two movement asks, in one pass

| STATUS | detail |
| --- | --- |
| **Partly buildable against this repo as it stands; resolve the gaps against the place** | Line check 2026-12-15: `Locomotion.luau` 42, `LocomotionSet.IDS` jump 507765000 and fall 507767968 (lines 55-56), `Landing.luau` 4-10 (facts at 7-9), `Landing.CFG` 34, `Landing.heightFor` 109, `Landing.start` 194 and `Landing.landed` 174 match this repo; `Locomotion.pick` moved here to 79-99, and `PlayerMoves` has `humanoid()` 30-33 and `CharacterAdded` 66. The build chat must resolve against the place: `client/FootDust.luau` and its `Landed` listener are **absent** here (v633 is build-chat only), and `MovePoseRunner.turn`, `walkReverse` and `turnAlign.RigidityEnabled` are **absent** here (v634/v635 are build-chat only). Line numbers below are left as written: the place is the truth, the repo is behind. |

Master's words: "also i want to add a double jump and a crater liek floor breaking impact when u land from further up".

Build-chat work only. Nothing here is in `src` yet, and the read-only facts come from this repo's copy:
`client/PlayerMoves.luau`, `client/Locomotion.luau`, `shared/Landing.luau`, `shared/LocomotionSet.luau`.
`client/FootDust.luau` is in the build chat only (v633), so its internals are quoted from the save note.

## 1. Double jump

- **Where:** `client/PlayerMoves.luau`. It already owns the client's movement input (Shift, phone stick edge)
  and has `humanoid()` and `CharacterAdded`. `Locomotion.pick` (`client/Locomotion.luau:81-102`) already maps
  humanoid state to clip name, and `MovePoseRunner` is the one clip loader. Do not add a loader or a
  `WalkSpeed` writer.
- **How:** on `UserInputService.JumpRequest`, if the state is `Freefall`, `HG_Jumps` (per-character counter) is
  under 2, and the last air jump was more than 0.2 s ago: set the flag and call
  `humanoid:ChangeState(Enum.HumanoidStateType.Jumping)`. This is the standard double jump; the Roblox docs
  ship the same sample ([Humanoid.Jumping](https://create.roblox.com/docs/reference/engine/classes/Humanoid/Jumping),
  [ChangeState](https://create.roblox.com/docs/reference/engine/classes/Humanoid/ChangeState),
  [devforum](https://devforum.roblox.com/t/how-would-a-double-jump-work/3109322)). No ragdoll: do not disable
  states and do not touch `Humanoid.BreakJointsOnDeath` or any rig joint.
- **One flag per airborne trip:** `jumpsUsed` starts at 0, becomes 1 on `StateChanged` to `Jumping` (count the
  state, not the key, so the phone jump button and scripted jumps count too), becomes 2 on the air jump, and
  resets on `Landed` and `Running`. A walk off a ledge (`Freefall` with no `Jumping`) sets it to 1, so a ledge
  gives one air jump, not two.
- **Keep horizontal speed:** `ChangeState(Jumping)` reuses `JumpPower`; do not lower `WalkSpeed` and do not
  zero the X/Z velocity. If the state change kills momentum on the R6 rig, the fallback is
  `root.AssemblyLinearVelocity = Vector3.new(v.X, jv, v.Z)` with `jv = humanoid.UseJumpPower and humanoid.JumpPower
  or math.sqrt(2 * 196.2 * humanoid.JumpHeight)` - that writes Y only.
- **Clip:** the second jump enters `Jumping`, so `Locomotion.pick` returns `"jump"` and `MovePoseRunner` plays
  `LocomotionSet.IDS.jump = 507765000` (rate 1, priority Action, not looped); freefall plays `fall = 507767968`
  (looped). No new clip and no change to `LocomotionSet.ORDER`.
- **Jump power today:** nothing in this repo sets `JumpPower` or `JumpHeight` (only `PickaxeSwing` saves and
  restores it). `client/Locomotion.luau:42` publishes the live value as `HG_MoveJump`. The stock default the
  landing doc assumes is `JumpPower 50`, gravity 196.2, a 6.4-stud jump (`shared/Landing.luau:4-10`). Do not
  change it for the double jump.
- Print `HG_Jumps` on the character/player so the proof can read the count.

## 2. Landing crater

**Choice: one anchored flat Part with one `Decal` on its top face, non-collidable, from a fixed pool.** On
the third-person camera a dark cracked disc under the feet reads as a floor impact; a mesh or particle ring
is not needed at this size.

- **No collision, ever:** `Anchored = true`, `CanCollide = false`, `CanQuery = false`, `CanTouch = false`,
  `CastShadow = false`, `Massless = true`, `Transparency = 0` on the part and the image on the `Decal`.
  The mine floor's seam drop is a real hole; this adds no geometry to the physics world, so it cannot make
  that worse.
- **Cost:** 1 part (12 tris) + 1 `Decal` (2 tris) = 1 extra draw call while visible; decals do not batch
  ([performance docs](https://create.roblox.com/docs/performance-optimization/improve)). A flat 2-triangle
  mesh would be cheaper in tris ([devforum](https://devforum.roblox.com/t/meshparts-beams-or-particles-to-replace-huge-quantity-of-decals/2736438))
  but needs an uploaded mesh and a texture; a `Decal` stretches one image on a face with no upload and no
  UV work ([textures and decals](https://create.roblox.com/docs/parts/textures-decals)). Pool of **4** parts
  made once = 4 parts and 4 draw calls at most, ever.
- **Size and fade:** disc about 6 studs across at 8 studs fall, up to 9 studs at 30+; fade `Decal.Transparency`
  0 -> 1 over 0.7 s with `TweenService`, then hide the part and return it to the pool - the docs' own decal
  fade ([Decal](https://create.roblox.com/docs/reference/engine/classes/Decal)). A 1024 px or smaller image,
  reused by every crater.
- **Why not the others:** a particle ring is a second emitter beside the dust, does not batch, and from the
  third-person camera reads as smoke, not a floor impact; an actual hole changes collision.

## 3. Where the trigger goes

One event: the **local humanoid's `StateChanged` to `Landed`** in `client/FootDust.luau` - the listener that
already sets the landing puff's size from fall height (capped at 8 studs) and plays the step sound. Give that
callback a `landed(fallHeight, position, normal)` that drives dust, sound and crater together; no second
listener. Server-side, `shared/Landing.luau` `Landing.start` watches the same `Landed` state and calls
`Landing.landed` for tiers and damage; leave that as the authority for health.

- **Threshold: fall height >= 8 studs** (downward speed >= 56 studs/s, `sqrt(2 * 196.2 * 8) = 56.03`). It is
  above the stock jump's 6.4 studs / 50 studs/s, so a normal hop never fires it, and it is exactly the 8-stud
  cap the dust already carries, so the largest puff and the first crater are the same landing.
- Crater size scales with height from 8 to 30 studs and stops growing there; dust keeps its own cap at 8.

## 4. Proof steps for the build chat

1. **Top of the second jump:** one frame (`HG_ClipState == "jump"`, `HG_Jumps == 2`) plus a print of
   `HG_Jumps`, `root.Position.Y` and the clip name; the clip is `jump` (507765000), not `idle`.
2. **Crater landing:** drop from 20 studs (fall speed ~88.6 > heavy 87) and take one frame within 0.2 s of
   landing: the disc is visible under the feet and `HG_ClipState` is not `jump`.
3. **Numbers to print:** jump count, fall height (`Landing.heightFor(v)` from the landing speed), crater part
   count in the workspace (must stay 4 with 1 active), and `Decal.Transparency` mid-fade.
4. **Small hop:** stock 6.4-stud jump lands with no crater and no part activated.
5. **Pool wrap:** land 6 times; part count stays 4.

## 5. Risks

- **Slope or stair:** place the disc from a downward raycast hit: `CFrame.lookAt` along the hit normal, lifted
  0.03 studs off the surface; skip the crater when the normal is more than 35 degrees off vertical (stairs and
  cliffs get dust only). Never place it at `root.Position.Y - 3` blindly - that clips into rocks and steps.
- **Small hop:** the 8-stud threshold is the guard; also ignore a landing during the respawn window.
- **Part pile-up:** the pool is the guard; no `Instance.new` on landing after start-up.
- **Locked movement:** keep all of it out of `MovePoseRunner.turn`, `walkReverse`,
  `turnAlign.RigidityEnabled` and the walk clip id - `scripts/test/test_backward_walk.py` fails on any of
  those without a baseline edit. The double jump adds no loader and no `WalkSpeed` writer
  (`test_one_play_driver.py` stays green); the crater adds no collision and no change to `Landing.CFG`.
- **Mobile:** `JumpRequest` fires for the phone jump button; the 0.2 s debounce stops one tap spending both jumps.
