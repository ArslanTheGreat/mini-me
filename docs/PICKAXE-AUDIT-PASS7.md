# Pickaxe feel pass 7 audit (TEST ONLY)

- Pass 7 is TEST ONLY: 0 Studio Play frames; Studio Play checklist owed on TahaLaptop.
- Locked contract: one hit per click, three-swing pattern (down/left/right), bare hand nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), trail/aura/flash false, no trail/aura/pointlight/attachment on the tool. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
- Scope: SAVE-LOCK.md and Boofy read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save, no publish. The 4 outside-lane world/map failures were not touched.

## Round 01: Run start push

- Fault: Starting a sprint moved the carry straight into the sprint bob with no push beat.
- Fix: Add RUN_PUSH 0.022 and RUN_PUSH_BLEND 0.09, set st.runPush on the run target crossing into sprint, dip lift by it, expose runPush in the pose and HG_PickCarryRunPush, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass7_round01.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 02: Landing strafe cut

- Fault: Landing while strafing kept the full moving landing dip, so side landings read as heavy as forward ones.
- Fix: Add LAND_STRAFE_CUT 0.25 and multiply landMove by clamp(1 - strafe * landStrafeCut, 0.5, 1) after the forward move cut, keeping the pass 6 round 5 pin.
- Test: `scripts/test/test_pickaxe_feel_pass7_round02.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 03: Strafe start push

- Fault: Starting a strafe jumped straight to the side lean with no push accent.
- Fix: Add STRAFE_PUSH 0.012 and STRAFE_PUSH_BLEND 0.10, set st.strafePush when the strafe sign turns on, add the push sway in the last strafe direction, expose strafePush in the pose and HG_PickCarryStrafePush, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass7_round03.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 04: Turn start bank accent

- Fault: Starting a turn jumped straight to the turn bank with no start accent.
- Fix: Add TURN_START 0.014 and TURN_START_BLEND 0.09, set st.turnStart when the turn target turns on, add the start bank in the turn direction, expose turnStart in the pose and HG_PickCarryTurnStart, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass7_round04.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 05: Walk forward lean

- Fault: Walking added no small forward lean or head drop, so the shoulder carry stood upright through the walk.
- Fix: Add WALK_LEAN 0.010 and WALK_HEAD 0.008 and add the pace-scaled back lean and head drop after the carry weight fold, before the walk push dip.
- Test: `scripts/test/test_pickaxe_feel_pass7_round05.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 06: Walk stop settle

- Fault: Stopping a walk ended the walk bob with no settle dip.
- Fix: Add WALK_STOP 0.014 and WALK_STOP_BLEND 0.12, detect the walk target dropping below 0.05 from above 0.2 into st.walkStop, dip the carry by it, expose walkStop in the pose and HG_PickCarryWalkStop, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass7_round06.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 07: Landing rebound move cut

- Fault: A moving landing kept the full standing rebound bounce, so running landings popped back up too far.
- Fix: Add LAND_REBOUND_MOVE_CUT 0.4 and damp rebound by clamp(1 - (pace + run) * reboundMoveCut, 0.5, 1) before lift adds it.
- Test: `scripts/test/test_pickaxe_feel_pass7_round07.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 08: Turn exit run boost

- Fault: Sprinting out of a turn used the same exit counter-sway as walking, so fast turn exits read weak.
- Fix: Add TURN_EXIT_RUN 0.5 and add a run-scaled term to the turn exit counter-sway after the base exit term.
- Test: `scripts/test/test_pickaxe_feel_pass7_round08.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 09: Stage drop depth

- Fault: All three swings used the same drop depth, so left and right stage drops read the same as down.
- Fix: Add DROP_DEPTH_STAGE { 1.0, 0.88, 1.18 } and dropDepthFor(stage) clamped to 0.75..1.25, scale dropTarget by stageDepth in step, and keep the pass 6 round 9 pin.
- Test: `scripts/test/test_pickaxe_feel_pass7_round09.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 10: Stage lean depth

- Fault: All three swings used the same stage lean depth, so the left and right shoulder leans matched.
- Fix: Add LEAN_DEPTH_STAGE { 1.0, 1.1, 0.9 } and leanDepthFor(stage) clamped to 0.75..1.25, scale leanTarget by leanDepth in step, and keep the pass 5 round 11 pins.
- Test: `scripts/test/test_pickaxe_feel_pass7_round10.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 11: Stage lift depth

- Fault: All three swings used the same stage lift depth, so the right diagonal lift matched the left.
- Fix: Add LIFT_DEPTH_STAGE { 1.0, 0.92, 1.12 } and liftDepthFor(stage) clamped to 0.75..1.25, scale liftTarget by liftDepth in step, and keep the pass 5 round 12 pins.
- Test: `scripts/test/test_pickaxe_feel_pass7_round11.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 12: Return hold strafe cut

- Fault: Strafing while returning kept the forward-move hold length, so side movement paused the return longer than it should.
- Fix: Add RETURN_HOLD_STRAFE_CUT 0.2 and shorten hold by clamp(1 - |strafe| * holdStrafeCut, 0.5, 1) after the move hold cut, keeping the pass 6 round 12 pin.
- Test: `scripts/test/test_pickaxe_feel_pass7_round12.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 13: Streak slash heat

- Fault: Hit streak did not raise the slash hot mix beyond the pass 6 hot factor, so the streak arc stayed pale.
- Fix: Add PickaxeJuice.hitStreakSlash(streak) clamped to 0..0.24 and 1.0..1.15, scale hotMix by it in the slash after hitStreakHot, and keep the pass 6 round 13 pin.
- Test: `scripts/test/test_pickaxe_feel_pass7_round13.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 14: Streak impact flash

- Fault: Hit streak kept the same impact frame opacity, so follow-up flashes stayed as soft as the first hit.
- Fix: Add PickaxeJuice.hitStreakFlash(streak) clamped to 0..0.24 and 0.88..1.0, scale impact frame transparency by it after the streak glow line, and keep the pass 6 round 16 pin.
- Test: `scripts/test/test_pickaxe_feel_pass7_round14.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 15: Streak spark heat

- Fault: Hit streak sparks kept the same hot colour mix, so the burst did not warm up through a streak.
- Fix: Add PickaxeJuice.hitStreakHeat(streak) clamped to 0..0.24 and 1.0..1.25, scale spark hotMix by it after the streak addition, and keep the pass 6 round 15 pin.
- Test: `scripts/test/test_pickaxe_feel_pass7_round15.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 16: Streak slash stagger

- Fault: Hit streak kept the same slash segment stagger, so the streak arc opened as slowly as the first hit.
- Fix: Add PickaxeJuice.hitStreakSlashStagger(streak) clamped to 0..0.24 and 0.8..1.0, tighten the slash delay by it before startFade, and keep the pass 6 round 13 pins.
- Test: `scripts/test/test_pickaxe_feel_pass7_round16.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 17: Streak impact bar hold

- Fault: Hit streak kept the same impact bar hold, so the streak bar faded as fast as the first hit.
- Fix: Add PickaxeJuice.hitStreakBarHold(streak) clamped to 0..0.24 and 1.0..1.25, extend barSeconds by it before the bar layout, and keep the pass 7 round 14 pin.
- Test: `scripts/test/test_pickaxe_feel_pass7_round17.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 18: Respawn carry cleanup

- Fault: A respawn reset with no active state left stale carry attributes on the new character and its pickaxe tools.
- Fix: After state clears, reset now clears attributes on the current character and each pickaxe tool in it, keeping all pass 7 attributes and attach fields in the guard.
- Test: `scripts/test/test_pickaxe_feel_pass7_round18.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 19: Unequip bar cleanup

- Fault: Unequipping mid-hit cancelled the hit window but left the impact bar tween running and the bar and frame colours stale.
- Fix: Cancel and clear state.barTween in releaseTool, reset the bar size, position and colour, and reset the impact frame colour; keep the pass 6 round 18 pins.
- Test: `scripts/test/test_pickaxe_feel_pass7_round19.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.
