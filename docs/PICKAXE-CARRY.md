# Pickaxe carry: slung over the right shoulder unless swinging (TEST ONLY)

Master's words: "the pickaxe should be kept slung over the shoulder when just walking around
and moving but not while swinging".

**Status: TEST ONLY. 0 Studio Play frames. No save, no publish. `SAVE-LOCK.md` untouched.**
No Boofy read-only file touched. No gait, swing timing, hit frame, reach, one-hit-per-click or
owner call changed.

## What was built

- New small client module `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` (and the
  byte-identical HL/LM map copy `projects/hidden-gems/Client/PickaxeCarry.luau`). It moves only
  the existing R6 `HGGrip` Motor6D `C0` on `Right Arm -> Handle`: the handle centre sits behind
  the torso at `(0.35, 0.75, 0.65)` in Torso space, with the steel head up, back and over the
  right shoulder and the butt down across the back, a diagonal sling. The carry pose is held
  when the pickaxe is equipped and the body is idle, walking, sprinting or jumping: the carry
  target does not depend on movement state.
- **Only while swinging it returns to the right fist grip:** `PickaxeCarry.isSwinging` reads
  `HG_SwingFrameNow ~= nil` or `HG_ComboPhase == "active"` (all three stages: 1 straight down,
  2 left diagonal, 3 right diagonal). `PickaxeSwing.luau` is not edited: the shoulder `C0`
  swing, 20-frame clock, contact frame 7, reach and one-hit-per-click rule are unchanged.
- **Smooth blend:** `PickaxeCarry.BLEND_SECONDS = 0.2` (between 0.15 and 0.25 s). The carry
  weight eases with smoothstep between the rest grip `GripC0` and the carry `C0`, so there is
  no snap or pop into a swing and back to carry after the sequence ends. At 60 fps the blend is
  about 12 frames; the pickaxe reaches the grip before contact frame 7 (0.233 s) and returns to
  the sling about 0.2 s after the swing ends.
- **R6 joint `C0` only:** the only joint write is `HGGrip.C0`; never `Right Shoulder.Transform`,
  no `Right Shoulder` write, no R15, no welded fake part, no trail or aura. `Handle.CFrame` is
  never assigned: the handle follows the existing `HGGrip` joint.
- **Cleanup:** `PickaxeClient.luau` has the small wiring: require the module (with a headless
  fallback), `attach` on equip / delayed fit, `detach` on unequip and removed pickaxe, and
  `reset` on `CharacterRemoving`. The module also restores the rest grip `C0` and clears
  `HG_PickCarry` / `HG_PickCarryState` on unequip, tool loss and respawn. Dead, NaN-health,
  seated or ragdolled bodies drop the carry target; a bare hand has no tool so it does nothing.
- **Proof attributes for the Play pass:** `HG_PickCarry` (number 0..1 carry weight) and
  `HG_PickCarryState` (`"carry"`, `"blend"`, `"swing"`, `"grip"`).
- **Files:** new `PickaxeCarry.luau` + map copy; small edits in `PickaxeClient.luau` + map
  copy; no edit in `PickaxeSwing.luau` and none in any Boofy read-only file.

## Tests

`scripts/test/test_pickaxe_carry.py` (7 tests, written first: 6 failures and 1 error on the
old source, then all pass):

- carry pose geometry: diagonal sling over the right shoulder, head up behind the shoulder,
  butt down across the back, 0.2 s blend, render step after `PickaxeSwing` and before
  `MoveStride` (priority +11, so the last hip writer is unchanged);
- carry target for idle, walking, sprinting and jumping (no movement gate);
- all three swings disable carry and return to carry after the sequence, no snap, blend model;
- bare hand does nothing and no fake parts or effects are made;
- unequip and respawn clear the carry pose and restore the rest grip `C0`;
- R6 joint `C0` only, no `Right Shoulder.Transform`, no R15, no direct handle write;
- map copy parity for `PickaxeCarry.luau` and the wired `PickaxeClient.luau`.

All 423 pickaxe tests pass (33 skipped on this VM because the luau binary is absent). Final full suite on the rebased `main` with this work: **3169 tests in 126.421 s, 309 skipped, 9 failures**, all outside this lane: `test_hl_lm_parity` (2: BETA client count `45 != 43`, and `HudLayout.luau` map parity), `test_project_tree` (`GemkinGuidebook` starter lookup), four map pass 15 / Rush tests (`test_finite_guard_before_floor`, `test_rush_line_simulation_survives_nan`, `test_secs_uses_finite_guard`, `test_rush_hud_writes_only_when_values_change`), `test_every_push_posts` (old headingless commits) and `test_standing_rules` (`BOARD-BOOFY.md` silent). No pickaxe or pickaxe carry test fails. `python3 scripts/maintain.py --check --tests 3169` passes with the count mirrored in `README.md` and `projects/hidden-gems/progress.json`; `baseline.py verify` prints BASELINE OK; `proof_ledger.py --check` passes (0 PLAY FRAME, 4 PC ONLY, 643 TEST ONLY); `queue_check.py` prints QUEUE OK. The render step uses `Enum.RenderPriority.Character.Value + 11`, after `PickaxeSwing` (+10) and before `MoveStride` (+12), so the last hip writer is unchanged and the movement writer-scope tests pass.

## What the TahaLaptop Play pass must check

Run Studio Play on current `main` with the pickaxe equipped and look at the rig from the
third-person camera (front, side and back):

1. **Idle carry:** pickaxe rests slung over the right shoulder, diagonal across the back,
   head up behind the right shoulder, handle/butt down across the back; it reads carried, not
   gripped for a hit. `HG_PickCarry` is 1 and `HG_PickCarryState` is `carry`.
2. **Walk carry:** walk forward, backward and diagonally; pickaxe stays slung over the
   shoulder and does not jump into the fist.
3. **Sprint carry:** sprint; pickaxe stays slung over the shoulder.
4. **Jump carry:** jump and land; pickaxe stays slung over the shoulder.
5. **Blend into each swing:** click three times and check all three swings in order (1
   straight down, 2 left diagonal, 3 right diagonal). Each click moves the pickaxe from the
   sling to the right fist grip smoothly (about 0.2 s, no snap), swings as before, and the hit
   still lands once on contact frame 7. No carry pose stays on the pickaxe during the swing.
6. **Blend back to carry:** after each swing ends (and after the three-swing sequence), the
   pickaxe returns smoothly to the slung carry pose in about 0.2 s.
7. **Cleanup:** unequip/put the pickaxe in the Backpack and respawn; the slung pose clears
   and no floating or stuck pickaxe remains; a bare hand does nothing; re-equip returns it to
   carry. Check `HG_PickCarryState` clears on unequip/respawn.
8. **Clean Output:** no red errors or warnings in the Studio Output; look for the one
   `[Pick] carry ready: pickaxe slung over the right shoulder unless swinging` line and no
   `attempt to index nil` or module-require errors.
9. **Scope check:** no trail, aura, welded fake part, R15 part or `Right Shoulder.Transform`
   write appears; the R6 walk/sprint gait is unchanged.

## Pass 12 carry audit - 20 fresh TEST ONLY rounds

Pass 12 audited `PickaxeCarry.luau` hard through 20 fresh rounds (base `bbff3bce` to round 20 `1751d02a`), each with a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass12/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` heading and a push. The BETA module and `projects/hidden-gems/Client/PickaxeCarry.luau` stay byte-identical.

Fixed in the carry: R1 `isSwinging` accepts only a finite non-negative `HG_SwingFrameNow` number and rejects invalid text, booleans, negative or non-finite values. R2 `isSwinging` ends at once when `HG_SwingDone` is true so stale attributes cannot block the return to carry. R3 `targetFor` requires a BasePart Handle. R4 `attach` rejects a non-BasePart Handle. R5 `targetFor` requires finite positive Health. R6 `resolve` requires Right Arm and Torso BaseParts. R7 `resolve` requires HGGrip `Part0 == Right Arm`. R8 attach and resolve accept only a finite `GripC0` CFrame. R9 `step` guards non-finite arm and torso CFrames. R10 `step` guards a non-finite `joint.C1`. R11 `resolve` accepts the `joint.C0` rest fallback only when finite and returns nil when no finite rest exists. R12 `step` resets a non-finite weight and clamps it to 0..1. R13 an invalid `BLEND_SECONDS` falls back to 0.2 s. R14 a long frame is capped to one third of the blend time so carry cannot snap in one step. R15 non-finite or zero `CARRY_OFFSET` and `CARRY_HEAD_DIR` fall back to the designed sling geometry. R16 `step` restores the joint and clears flags when character or tool is missing from state. R17 `step` restores any saved joint and clears stale carry flags when the grip joint is missing. R18 `attach` connects `Humanoid.Died` to detach the carry, and detach/reset disconnect it. R19 `clearAttributes` uses pcall so destroyed instances in respawn cleanup do not error. R20 `ensureBound` wraps `BindToRenderStep` in pcall and resets `bound` to false on failure so a later attach retries.

Carry behavior remains: idle, walking, sprinting and jumping keep the diagonal shoulder sling; all three swings (down, left diagonal, right diagonal) blend to the right fist grip over about 0.2 s and back to carry after each swing and after the sequence; no snap; unequip, backpack, death and respawn clear carry; bare hand does nothing; one hit per click; contact frame 7; R6 joint C0 only, never Right Shoulder.Transform, no R15, no trail or aura; gait R3 `7aef911e` untouched. All **443** pickaxe/carry tests pass; README/progress mirror **3209 tests**; full suite `Ran 3209 tests in 258.016s`, `FAILED (failures=13, skipped=5)` with 2 stale count mirrors fixed by maintain and 11 outside-lane failures remaining (no pickaxe, carry, sprint wind or movement failure). All 20 rounds stay `TEST ONLY`: carry Play frames for idle, walk, sprint, jump, the blend into each swing and back, and clean unequip/backpack/death/respawn with no floating pickaxe still owe TahaLaptop Studio Play; R6 rows 7 and 10 stay OPEN; real swing-match frames against clip 8860 and Master's MP4 still owed; no save or publish; `SAVE-LOCK.md` and Boofy read-only files untouched.

## Pass 13 carry and pickaxe audit - 20 fresh TEST ONLY rounds

Pass 13 audited the shoulder carry and pickaxe lane through 20 fresh rounds (base `b8cedba6` to round 20 `e8246552`), each with a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass13/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` heading and a push. `PickaxeCarry`, `PickaxeClient`, `PickaxeSwing`, `PickaxeClip` and `MineLifeClient` stay byte-identical to their map copies.

Fixed: R1 PickaxeCarry.targetFor returns 0 when tool.Enabled is false. R2 targetFor, attach and resolve require handle.Parent == tool. R3 PickaxeSwing.faceAim refuses non-number Health. R4 PickaxeCarry.detach wraps fallback character/tool attribute clears in pcall. R5 PickaxeCarry.attach same-state early return retries ensureBound. R6 carryBasis requires finite head magnitude before Unit. R7 carryHandleCFrame bounds CARRY_OFFSET magnitude to 3 studs. R8 carryBasis requires head axis up and back (Y > 0.1, Z > -0.05) clear of head and camera. R9 targetFor drops carry for hidden Handle transparency or LocalTransparencyModifier >= 1. R10 PickaxeClient.pickaxeIn requires a BasePart Handle. R11 PickaxeSwing.toolOf refuses a disabled pickaxe. R12 MineLifeClient.toolOnCharacter refuses a disabled pickaxe. R13 PickaxeClient.bindTool tears down swing and carry and clears bound when a reused Tool's ToolId changes away. R14 PickaxeClip.normalizeStage and patternTap map infinite stage/nextStage to 1. R15 PickaxeSwing.playR6 refuses non-number Health before comparing. R16 PickaxeSwing.attach requires tool.Parent == character. R17 PickaxeClient watch ChildRemoved clears equippedChar before detach. R18 PickaxeCarry.attach requires character.Parent. R19 PickaxeCarry.resolve rejects a Tool whose ToolId is no longer pickaxe. R20 PickaxeCarry step rebinds Humanoid.Died via rebindDied when the Humanoid appears or changes.

Carry behavior remains: idle, walking, sprinting and jumping keep the diagonal shoulder sling; all three swings (down, left diagonal, right diagonal) blend to the right fist grip over about 0.2 s and back to carry after each swing and after the sequence; no snap; unequip, backpack, death and respawn clear carry; disabled/locked or hidden pickaxe drops carry state; bare hand does nothing; one hit per click; contact frame 7; R6 joint C0 only, never Right Shoulder.Transform, no R15, no trail or aura; gait R3 `7aef911e` untouched. All **463** pickaxe/carry tests pass; README/progress mirror **3309 tests**; full suite `Ran 3309 tests in 220.058s`, `FAILED (failures=17, skipped=5)` with one pickaxe-side stale shim fixed after the run and 11 outside-lane failures remaining (no pass 13 pickaxe, carry, sprint wind or movement source test failure). All 20 rounds stay `TEST ONLY`: carry and pickaxe Play frames for idle, walk, sprint, jump, crouch, slide, vault, the ~0.2 s blend into each swing and back, disabled/hidden or reparented tool state, and clean unequip/backpack/death/respawn with no floating pickaxe still owe TahaLaptop Studio Play; R6 rows 7 and 10 stay OPEN; real swing-match frames against clip 8860 and Master's MP4 still owed; no save or publish; `SAVE-LOCK.md` and Boofy read-only files untouched.

## Pass 14 carry and pickaxe audit - 20 fresh TEST ONLY rounds

Twenty fresh pass 14 rounds in `projects/hidden-gems-beta`, each with a test failing first, a fix, a passing focused test, proof under `captures/pickaxe-audit-pass14/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` heading and a push. `PickaxeCarry`, `PickaxeClient`, `PickaxeSwing`, `PickaxeClip` and `MineLifeClient` stay byte-identical to their map copies.

Fixed: R1 PickaxeCarry.resolve finds and checks the Handle before reading handle.Parent (fixes a nil global Handle read on every carry frame). R2 PickaxeCarry.attach refuses a disabled or locked pickaxe. R3 PickaxeCarry.attach refuses a hidden Handle. R4 PickaxeClient bindTool disconnects an older ToolId watcher before a rebound tool gets a fresh one. R5 PickaxeClient refresh and CharacterAdded treat non-number and infinite Health as dead. R6 PickaxeSwing PreSimulation releases a non-number Health mid-swing. R7 PickaxeSwing PreSimulation cancels a swing when the pickaxe is unequipped or disabled. R8 PickaxeSwing.playR6 refuses infinite Health. R9 PickaxeSwing.faceAim refuses infinite Health. R10 PickaxeSwing.flatAimYaw rejects a flat aim whose magnitude overflows. R11 PickaxeSwing.attach refuses a disabled pickaxe. R12 PickaxeSwing.attach requires a parented character. R13 PickaxeSwing.attach requires a finite shoulder C0 anchor. R14 PickaxeSwing.playR6 wraps the render bind in pcall and resets writerBound on failure. R15 PickaxeSwing.toolOf and MineLifeClient.toolOnCharacter refuse a hidden Handle. R16 PickaxeClip.patternTap and patternStep reset an active stage above the pattern count. R17 MineLifeClient swing refuses non-number and infinite Health. R18 MineLifeClient contact refuses non-number and infinite Health. R19 MineLifeClient swingGap rejects an infinite or NaN tier gap. R20 MineLifeClient contact cancels when the pickaxe is no longer usable.

Carry and swing behavior remains: idle, walking, sprinting, jumping, crouching, sliding, rolling, vaulting, dashing, wall running and boosting keep the shoulder sling; all three swings (down, left diagonal, right diagonal) blend to the right fist grip over about 0.2 s and back to carry after each swing and after the sequence; no snap; unequip, backpack, death and respawn clear carry; disabled/locked, hidden or otherwise unusable pickaxe drops carry and cancels swings; bare hand does nothing; one hit per click; contact frame 7; R6 joint C0 only, never Right Shoulder.Transform, no R15, no trail or aura; gait R3 `7aef911e`, sprint wind `a66ad289` and shoulder carry untouched. All **483** pickaxe/carry tests pass; README/progress mirror **3389 tests**; full suite `Ran 3389 tests in 250.223s`, `FAILED (failures=6, skipped=5)` with 2 count mirrors fixed by maintain, one pickaxe-side stale mock fixed and one movement pass 19 count/window test fixed, leaving 2 named/board failures outside the lane; no pass 14 pickaxe, carry, sprint wind or movement source test fails. All 20 rounds stay `TEST ONLY`: carry and pickaxe Play frames for idle, walk, sprint, jump, crouch, slide, roll, vault, dash, wall run, the ~0.2 s blend into each swing and back, disabled/hidden/unusable tool mid-swing and at contact, and clean unequip/backpack/death/respawn with no floating pickaxe still owe TahaLaptop Studio Play; R6 rows 7 and 10 stay OPEN; real swing-match frames against clip 8860 and Master's MP4 still owed; no save or publish; `SAVE-LOCK.md` and Boofy read-only files untouched.

## Pass 15 carry and pickaxe audit - 20 fresh TEST ONLY rounds

Twenty fresh pass 15 rounds in `projects/hidden-gems-beta`, each with a test failing first, a fix, a passing focused test, proof under `captures/pickaxe-audit-pass15/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` heading and a push. `PickaxeCarry`, `PickaxeClient`, `PickaxeSwing`, `PickaxeClip` and `MineLifeClient` stay byte-identical to their map copies.

Fixed: R1 PickaxeCarry.carryHandleCFrame keeps the sling offset inside a per-axis shoulder envelope. R2 PickaxeCarry.carryBasis keeps the head axis inside a tighter up-back envelope. R3 PickaxeCarry.step refuses a non-finite carry C0 product and restores rest grip carry 0. R4 PickaxeCarry.step clears st.carrying on invalid arm/torso or joint C1 CFrame fallback. R5 PickaxeSwing.attach refuses a hidden Handle with nil-safe reads. R6 PickaxeSwing.playR6 refuses a non-finite shoulder or root C0 using finiteJointC0 with a finite headless mock fallback. R7 PickaxeSwing.playR6 refuses a detached character. R8 PickaxeSwing.PreSimulation releases a swing on infinite Health mid-swing. R9 PickaxeSwing.camShake cancels on non-number or infinite Health. R10 PickaxeSwing.camShake clears the current replacement Humanoid CameraOffset at shake end. R11 PickaxeSwing.release falls back to the finite start snapshot for non-finite live WalkSpeed or JumpPower. R12 PickaxeClip patternReset, patternTap and patternStep refuse a non-table state. R13 PickaxeSwing.attach does not anchor a sprint-wind-posed shoulder while HG_RunArmsWeight is above 0.002. R14 MineLifeClient.startStrike rejects an aim whose Magnitude overflows. R15 MineLifeClient.hookTool resets the pattern on any ToolId change. R16 MineLifeClient CharacterAdded checks the new Humanoid Health before watchTools. R17 MineLifeClient.swingGap sanitizes a bad HIT_INTERVAL fallback. R18 PickaxeClient.bindTool attaches an already equipped pickaxe at bind time. R19 PickaxeClient ToolId watcher defers refresh through refreshHook on every change. R20 PickaxeClient pendingFit rechecks ToolId, Enabled and Handle visibility before fit and attach.

Carry and swing behavior remains: idle, walking, sprinting, jumping, crouching, sliding, rolling, vaulting, dashing, wall running and boosting keep the shoulder sling; all three swings blend to the right fist grip over about 0.2 s and back to carry after each swing and after the sequence; no snap; unequip, backpack, death and respawn clear carry; disabled, locked, hidden or otherwise unusable pickaxe drops carry and cancels swings; bare hand does nothing; one hit per click; contact frame 7; R6 joint C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; gait R3 `7aef911e`, sprint wind `a66ad289` and shoulder carry untouched. All **503** pickaxe/carry tests pass; README/progress mirror **3457 tests**; full suite on the rebased closure tree `Ran 3457 tests in 204.287s`, `FAILED (failures=3, skipped=5)` leaving 3 outside-lane failures (2 named/board and 1 lighting/tool lane stale pin); the movement pass 20 close-out doc case was fixed and verified; no pass 15 pickaxe, carry, sprint wind or movement source test fails. All 20 rounds stay `TEST ONLY`: carry and pickaxe Play frames for idle, walk, sprint, jump, crouch, slide, roll, vault, dash, wall run, boost, the ~0.2 s blend into each swing and back, camera clipping of the shoulder offset, sprint wind plus carry, hidden/disabled/unusable tool mid-swing and at contact, ToolId swap and death/unequip/backpack/respawn cleanup still owe TahaLaptop Studio Play; R6 rows 7 and 10 stay OPEN; real swing-match frames against clip 8860 and Master's MP4 still owed; no save or publish; `SAVE-LOCK.md` and Boofy read-only files untouched.

## Pass 16 carry and pickaxe audit - 20 fresh TEST ONLY rounds

Twenty fresh pass 16 rounds in `projects/hidden-gems-beta`, each with a test failing first, a fix, a passing focused test, proof under `captures/pickaxe-audit-pass16/round-01` to `round-20`, a ledger row, a `FROM: BUCK` heading and a push. `PickaxeCarry`, `PickaxeClient`, `PickaxeSwing`, `PickaxeClip` and `MineLifeClient` stay byte-identical to their map copies.

Pass 16 fixed: `Pickaxe.tierFor` ±infinite level refusal; `Pickaxe.cooldown` non-finite/non-positive gap fallback; `PickaxeSwing.detach` stale old-tool unequip guard; shoulder joint replacement re-anchor; missing Right Arm refusal; server wall-time validation and non-negative contact delay; attach dead/NaN/infinite Health refusal; `SeatPart` seated guard in carry, swing and mine client; hat/hair accessory sling offset shift; Classic camera 8/12 bounds while carrying; `patternStep` corrupted `nextStage`; ToolId round-trip Equipped/Unequipped hook replacement; hidden Handle guards in both bind paths and `pickaxeIn`; startStrike play-refusal rollback, early refusal cooldown clear and faceAim-refusal rollback; ToolId watcher live swing stop; contact `FireServer` pcall; and Equipped/Unequipped ToolId recheck.

Carry and swing behavior remains: shoulder carry while idle, walking, sprinting, jumping, crouching, sliding, rolling, vaulting, dashing, wall running and boosting; right fist grip only while swinging with about 0.2 s smooth blend both ways; return to shoulder after each swing and the sequence; hidden, disabled or otherwise unusable pickaxe drops carry and cancels swings; bare hand does nothing; one hit per click; contact frame 7; R6 joint C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; gait R3 and sprint wind untouched. All **523** pickaxe/carry tests pass; README/progress mirror **3608 tests** on current main (pre-closure tested tree 3561); the pre-closure full suite was `Ran 3561 tests in 208.362s`, `FAILED (failures=5, skipped=5)` with two count-mirror fixes and one pickaxe stale-pin fix applied and verified focused, leaving 2 outside-lane failures. All 20 pass 16 rounds stay `TEST ONLY`: Play frames for hat/hair sling clearance, camera bounds, seated release, tool swap/respawn, dead/invalid Health refusal and the full carry/swing state list are still owed.
