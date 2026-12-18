# Pickaxe feel and look job

Date: 18 Dec 2026. Lane: Buffy. Status: code and tests only, 0 Studio Play frames.
Real Play proof is owed on TahaLaptop.

Master stopped numbered pickaxe test passes. Pass 52 is the last closed pass; pass 53 is not
started. This job is the real pickaxe feel and look work.

## What changed

### 1. Shoulder rest with the right arm holding the handle

`projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and the byte-identical map copy
`projects/hidden-gems/Client/PickaxeCarry.luau`:

- The right arm now poses through `Right Shoulder.C0` only. No `Right Shoulder.Transform`,
  no R15, no direct `Handle.CFrame` write.
- The hand holds the grip in front of the right shoulder. The shaft lies on the right
  shoulder top. The head sits just above and behind the shoulder.
- The pose is active while standing idle, walking, running, sprinting and jumping. It does
  not gate on movement state.
- While a swing is active (`HG_SwingFrameNow` or `HG_ComboPhase == "active"`), carry does
  not write `Right Shoulder.C0`; `PickaxeSwing` owns the shoulder for the swing. When the
  swing stops, carry blends the arm and pickaxe back to the shoulder rest.
- Detach, death and reset restore both `HGGrip.C0` and the base `Right Shoulder.C0`.

### 2. Visible slash on every swing

`projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and the byte-identical map
copy `projects/hidden-gems/Client/PickaxeJuiceClient.luau`:

- Watches `HG_ComboPhase`. When it becomes `"active"` at swing start, it draws the slash arc
  at the pickaxe head (or in front of the root if the handle is missing).
- The slash uses the existing pooled arc and `CONFIG.slashSeconds = 1.0`, so it lingers
  about one second and fades out.
- A hit still draws sparks, chips, flash, impact frame and sound at the contact point. The
  slash is not drawn twice for the same swing.
- Camera shake stays opt-in through `/shake` (`HG_CamShake`). No automatic screen shake.
  No heavy glow or new asset was added.

### 3. Impact on ore nodes too

`projects/hidden-gems-beta/src/server/PhysicalMining.luau` and the byte-identical map copy
`projects/hidden-gems/Server/PhysicalMining.luau`:

- The ore-node hit branch now fires the `Impact` remote to the player and nearby players,
  with the face point and hit colour. Ore nodes now get the same light spark/chip burst as
  seams.
- Seam hits keep the existing `Impact` path.

### 4. Existing pickaxe rules kept

- One hit per click.
- Repeating three-swing pattern: down, left diagonal, right diagonal (`PickaxeClip`).
- Bare hand does nothing.
- Upright in the right fist with the head above and forward while swinging.
- Light hits and breaks.
- Protected `Pickaxe.luau` was not edited. No map, movement, HUD, lighting, card or NPC
  file was touched. Boofy's 13 read-only files and `SAVE-LOCK.md` were not touched. No save
  and no publish.

## Research summary: The Forge and comparable Roblox mining games

Full notes are in `docs/FORGE-PICKAXE-RESEARCH.md` and `docs/PICKAXE-FEEL-RESEARCH.md`.

- The Forge (Roblox): left click tap is one swing; optional hold-to-mine loops swings.
  Mining is stat-driven (mining speed, mining power, luck). Rocks are HP boxes with a
  minimum power gate. The exact animation frames and hitbox are not published.
- Comparable Roblox mining games use a Tool with `Activated`, a debounce or animation gate
  for one hit per swing, a contact marker at the hit frame, and a client-to-server hit
  event. Stock R6 has no elbow or wrist joint, so the arm swing is shoulder rotation only.
- Feel guidance: short anticipation, clear contact, follow-through, body weight, light
  impact feedback on every hit, and no automatic camera shake for mining. A slash crescent
  usually lasts 0.15 to 0.4 s; Master asked for about one second, so the arc lingers 1.0 s.
- What fits our R6 three-swing pattern: keep the locked 20-frame clip and contact frame 7,
  keep one hit per click, show the slash on every swing (not only on a hit), keep the
  impact light (sparks, chips, short flash), and keep camera shake opt-in. The shoulder
  rest uses the existing `HGGrip` and `Right Shoulder` Motor6D `C0` joints only.

## Tests run (repo side, TEST ONLY)

- `python3 -m unittest scripts.test.test_pickaxe_feel_look -v`
- `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py'`
- Map copies checked byte-identical with `cmp`.

## Before Play check

Self-review on 18 Dec 2026 found and fixed three real issues before the TahaLaptop Play test:

1. **Shoulder rest geometry was wrong.** The old grip point was 0.69 studs away from the
   stock R6 hand, so the pickaxe floated out of the hand. The shaft also crossed the head
   block and the arm crossed the torso. The rest pose now uses the real stock R6 hand point:
   the right arm points forward at shoulder height, the hand holds the grip at
   `(1.5, 0.5, -1.32)` in torso space, the shaft lies on the right shoulder top at about
   `(1.5, 1.05, 0)`, and the head sits above and behind the shoulder at about
   `(1.5, 1.62, 1.37)`. The shaft stays right of the head block (`x > 1`), so it does not
   cross the head or the left side of the torso. Strafe side lean is clamped to `-0.06..0.06`
   so the arm does not clip the torso on a hard strafe.
2. **Swing start snapped.** `PickaxeSwing` reset `Right Shoulder.C0` to the stock rest pose
   in one frame, so the arm dropped from the shoulder rest before the swing. It now remembers
   the pose at swing start and blends to the swing pose over 0.1 s. The return after the swing
   still blends through `PickaxeCarry` over its normal weight blend.
3. **Swing-start slash sat on the shoulder.** At the first swing frame the pickaxe is still
   on the shoulder, so the slash arc appeared behind the shoulder. The swing-start slash now
   sits in front of the character at chest height; the handle head is only a fallback.

The slash still lingers about 1 second and clears on stop. The impact effect still fires
only on a real hit (seam or ore node) and stays light: sparks, chips, short flash, no
screen shake unless `/shake` is on.

## Integration check before Play

Read-only check on 18 Dec 2026, code only, 0 Studio Play frames. Protected `Pickaxe.luau` was
read and not edited.

- **Tool build and grip**: `Tools.luau` calls `Pickaxe.build`; protected `Pickaxe.luau` builds
the Tool and `HGGrip` Motor6D on `Right Arm` to `Handle`. `Pickaxe.grip` sets `GripC0` and
`GripC1`. It does not call carry, swing or juice, and it does not need to.
- **Equip and carry**: `PickaxeClient.luau` is a `BetaClient` LocalScript. On `Tool.Equipped`
it calls `fit`, `PickaxeSwing.attach`, `PickaxeSwing.idle`, then `PickaxeCarry.attach`. On
`Unequipped` it calls `PickaxeSwing.detach` and `PickaxeCarry.detach`. `PickaxeCarry` also
attaches on load if the pickaxe is already in the character.
- **Swing**: `MineLifeClient.luau` hooks `Tool.Activated` and the `HG_Swing` input. On a click
it publishes `HG_ComboPhase = "active"` and calls `PickaxeSwing.play`, which runs
`PickaxeSwing.playR6`. The swing writes `Right Shoulder.C0` at `Character + 10`.
- **Slash**: `PickaxeJuiceClient.luau` is a `BetaClient` LocalScript, so it runs in Play
without a require. It watches `HG_ComboPhase` on the character and draws the slash on the
change to `"active"`. It also binds the `Impact` remote for sparks, chips and flash.
- **Impact**: `PhysicalMining.luau` fires the `Impact` remote for seam hits and for ore-node
hits. `MineLifeClient` sends the `Swing` remote at the contact frame, and the server runs
`PhysicalMining.strike`.
- **Writer order for `Right Shoulder.C0`**: `MoveFeel` at `Character + 1` skips the right
shoulder when a Tool is carried; `PickaxeSwing` at `Character + 10` owns the shoulder during
a swing; `PickaxeCarry` at `Character + 11` owns the shoulder rest and skips the write while
`HG_SwingFrameNow` or `HG_ComboPhase == "active"`. `StancePoseRunner` at `Character + 11`
writes only `RootJoint`, `Neck` and the hips. `MoveStride` at `Character + 12` writes only
the hips. `MovePoseRunner` writes no joint `C0`. No other player script writes
`Right Shoulder.C0` each frame.
- **Missing wiring found and fixed**: `PickaxeClient.bindTool` attached carry for a pickaxe
that was already in the character at bind time, but it did not attach the swing first. On
that path `PickaxeSwing.attach` could run later from the delayed fit after carry had posed
the shoulder, so the rest anchor could capture the carry pose instead of the stock R6 base.
`bindTool` now fits the tool, records `equippedChar`, attaches the swing, idles the swing,
then attaches carry, in the same order as `Tool.Equipped`.
- **Other pickaxe files**: `PickaxeClip.luau` is pure clip data; `PickaxeTiers.luau` is pure
tier data; `PickaxeIK.luau` is a disabled R6 stub that returns nil; `ToolUse.luau` calls
`PhysicalMining.strike` for the pickaxe. No protected `Pickaxe.luau` change is needed.

## Play checklist for TahaLaptop

Use one real Play session. One real proof is enough. Look at these and correct by eye:

1. **Shoulder rest, idle**: hold the pickaxe and stand still. The right arm holds the handle
   in front of the right shoulder. The shaft lies on the right shoulder top. The head is just
   above and behind the shoulder. The pickaxe is not floating behind the back or pointing
   sideways, and the shaft does not cross the head or the left side of the torso.
2. **Shoulder rest, walk**: walk forward. The pickaxe stays on the shoulder and does not
   jump to the hand.
3. **Shoulder rest, sprint**: sprint. The pickaxe stays on the shoulder with the arm still
   holding the handle.
4. **Shoulder rest, jump**: jump and land. The pickaxe stays on the shoulder in the air and
   on landing.
5. **Swing start and return**: click once. The pickaxe comes off the shoulder into the right
   fist in front. After the swing stops, it returns to the shoulder rest. Repeat three
   clicks and check the down, left diagonal, right diagonal pattern.
6. **Slash linger**: each swing leaves a visible slash arc. It stays visible for about one
   second, then fades out. It is light and clean, with no heavy glow and no screen shake.
   Check a swing that misses a rock too.
7. **Impact at hit**: hit a rock seam and an ore node. A small spark/chip burst appears at
   the contact point, with no screen shake.
8. **Rules**: one hit per click; bare hand does nothing; the pickaxe stays upright in the
   right fist with the head above and forward while swinging; light hits and breaks still
   work.
9. **R6 check**: the rig is stock R6. Only joint `C0` moves. No `Right Shoulder.Transform`
   and no R15.

If the shoulder rest angle or the arm pose looks wrong in Play, adjust
`PickaxeCarry.SHOULDER_GRIP` and `PickaxeCarry.SHOULDER_HEAD_DIR` in `PickaxeCarry.luau`
and copy the file to `projects/hidden-gems/Client/PickaxeCarry.luau`.

## What Master needs to know

- Nothing in this job required editing protected `Pickaxe.luau`.
- Real Play proof on TahaLaptop is still owed. The repo-side tests cannot prove the look.
- The shoulder rest uses the stock R6 arm, which has no elbow. The hand reaches the grip in
  front of the chest; the arm is straight. If Master wants a bent elbow, that needs a rig
  change and is outside this job.
