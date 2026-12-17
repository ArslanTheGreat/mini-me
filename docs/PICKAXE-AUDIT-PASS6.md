# Pickaxe feel pass 6 audit (TEST ONLY)

- Pass 6 is TEST ONLY: 0 Studio Play frames; Studio Play checklist owed on TahaLaptop.
- Locked contract: one hit per click, three-swing pattern (down/left/right), bare hand nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), trail/aura/flash false, no trail/aura/pointlight/attachment on the tool. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
- Scope: SAVE-LOCK.md and Boofy read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save, no publish. The 4 outside-lane world/map failures were not touched.

## Round 01: Run-to-walk settle

- Fault: Dropping from sprint to walk ended the fast bob with no settle beat, so the shoulder carry popped.
- Fix: Add SETTLE_DIP 0.016 and SETTLE_BLEND 0.14, detect a run target drop while walking in motionNow into decaying st.runSettle, add the settle dip, expose settle in the pose and HG_PickCarrySettle, and reset the field in attach.
- Test: `scripts/test/test_pickaxe_feel_pass6_round01.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 02: Walk push dip

- Fault: Starting a walk moved the carry straight into the walk bob with no push beat.
- Fix: Add WALK_PUSH 0.020 and WALK_PUSH_BLEND 0.10, set st.walkPush on the walk target crossing into motion, dip lift by it, expose walkPush in the pose and HG_PickCarryWalkPush, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass6_round02.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 03: Turn exit counter-sway

- Fault: Ending a turn snapped the bank straight to rest with no counter-sway.
- Fix: Add TURN_EXIT 0.018 and TURN_EXIT_BLEND 0.10, detect the turn dropping below 0.1 from above 0.25 into decaying st.turnExit with last turn sign, add counter-sway to side, expose turnExit in the pose and HG_PickCarryTurnExit, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass6_round03.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 04: Strafe stop settle

- Fault: Stopping a strafe let the side sway end without a settle beat.
- Fix: Add STRAFE_STOP 0.015 and STRAFE_STOP_BLEND 0.11, detect strafe magnitude dropping below 0.1 from above 0.2 into decaying st.strafeSettle, add the settle sway with the last strafe sign, expose strafeSettle in the pose and HG_PickCarryStrafeSettle, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass6_round04.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 05: Landing move cut

- Fault: Landing while running or walking used the full standing dip depth, so moving landings read too heavy.
- Fix: Add LAND_MOVE_CUT 0.35 and clamp the landing dip by landMove = clamp(1 - (pace + run) * landMoveCut, 0.4, 1); update the pass 5 round 4 pin.
- Test: `scripts/test/test_pickaxe_feel_pass6_round05.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 06: Air strafe lean

- Fault: Air strafe cut removed the side sway completely, so steering in the air read dead.
- Fix: Add AIR_STRAFE_LEAN 0.02 and add strafe * air * airStrafeLean * carryWeight to side after the air cut so air steering keeps a small lean.
- Test: `scripts/test/test_pickaxe_feel_pass6_round06.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 07: Backpedal stop settle

- Fault: Stopping a backpedal ended the pull with no settle beat.
- Fix: Add BACK_SETTLE 0.016 and BACK_SETTLE_BLEND 0.10, detect the backpedal dropping below 0.05 from above 0.15 into decaying st.backSettle, add the settle push to back, expose backSettle in the pose and HG_PickCarryBackSettle, and reset the field in attach.
- Test: `scripts/test/test_pickaxe_feel_pass6_round07.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 08: Idle drift move cut

- Fault: Idle side and bend drift kept full amplitude while moving, so it fought the walk sway.
- Fix: Add IDLE_DRIFT_MOVE_CUT 0.7 and scale idleDrift and idleBend by driftCut = clamp(1 - (pace + run) * idleDriftMoveCut, 0.2, 1); update the pass 4 round 4 pins.
- Test: `scripts/test/test_pickaxe_feel_pass6_round08.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 09: Stage drop blend

- Fault: All three swings eased the drop in over the same blend, so the stage drop timing felt flat.
- Fix: Add DROP_BLEND_STAGE { 1.0, 0.85, 1.15 } and dropBlendFor(stage) clamped to 0.7..1.3, scale dropBlend by stageDrop in step, and keep the pass 4 round 12 pins.
- Test: `scripts/test/test_pickaxe_feel_pass6_round09.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 10: Stage lean blend

- Fault: All three swings eased the stage lean in over the same blend, so left and right lean timing matched.
- Fix: Add LEAN_BLEND_STAGE { 1.0, 1.15, 0.9 } and leanBlendFor(stage) clamped to 0.75..1.3, scale leanBlend by stageLean in step, and keep the pass 5 round 11 pins.
- Test: `scripts/test/test_pickaxe_feel_pass6_round10.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 11: Stage swing lift blend

- Fault: All three swings eased the stage lift in over the same blend, so diagonal lift timing matched.
- Fix: Add SWING_LIFT_STAGE { 1.0, 0.9, 1.15 } and swingLiftBlendFor(stage) clamped to 0.75..1.3, scale liftBlend by stageLift in step, and keep the pass 5 round 12 pins.
- Test: `scripts/test/test_pickaxe_feel_pass6_round11.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 12: Return hold move cut

- Fault: The return hold stayed the same length while walking or sprinting, so the carry paused behind moving legs.
- Fix: Add RETURN_HOLD_MOVE_CUT 0.35 and shorten hold by clamp(1 - (holdPace + holdRun) * holdCut, 0.3, 1) in step while keeping the pass 2 round 19 and pass 4 round 9 pins.
- Test: `scripts/test/test_pickaxe_feel_pass6_round12.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 13: Streak slash span

- Fault: Hit streak did not widen the slash arc, so follow-up hits swept the same span as the first hit.
- Fix: Add PickaxeJuice.hitStreakSpan(streak) clamped to 0..0.24 and 1.0..1.08, widen the slash span by it in PickaxeJuiceClient, and keep the pass 2 round 10 pin.
- Test: `scripts/test/test_pickaxe_feel_pass6_round13.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 14: Streak bar tint

- Fault: The impact bar kept the same hot mix through a streak, so follow-up bars did not warm up.
- Fix: Add PickaxeJuice.hitStreakTint(streak) clamped to 0..0.24 and 0.5..0.7, tint the impact bar by it in PickaxeJuiceClient, and update the pass 3 round 17 pin.
- Test: `scripts/test/test_pickaxe_feel_pass6_round14.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 15: Streak spark size

- Fault: Hit streak sparks kept the same size, so the burst did not build through a streak.
- Fix: Add PickaxeJuice.hitStreakSize(streak) clamped to 0..0.24 and 1.0..1.18 and scale spark size by it in PickaxeJuiceClient, keeping the pass 2 round 11 pin.
- Test: `scripts/test/test_pickaxe_feel_pass6_round15.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 16: Streak impact hold

- Fault: Hit streak impact frames stayed the same length, so the freeze did not grow on follow-up hits.
- Fix: Add PickaxeJuice.hitStreakHold(streak) clamped to 0..0.24 and 1.0..1.12 and scale the impact frame seconds by it in PickaxeJuiceClient, keeping the pass 3 round 17 pins.
- Test: `scripts/test/test_pickaxe_feel_pass6_round16.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 17: Streak slash tail alpha

- Fault: Hit streak kept the same slash tail opacity, so the streak arc stayed as soft as the first hit.
- Fix: Add PickaxeJuice.hitStreakTail(streak) clamped to 0..0.24 and 0.85..1.0 and scale tailAlpha by it in PickaxeJuiceClient, keeping the pass 2 round 12 pin.
- Test: `scripts/test/test_pickaxe_feel_pass6_round17.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 18: Unequip hit cleanup

- Fault: Unequipping mid-hit left the impact frame, bar, tint, slash cursor and hit-window stamps live.
- Fix: Reset impactToken, nextSlash, impactTimes, hitHeat, hitStreak and lastHitClock in releaseTool, hide the impact frame and bar, and disable the impact tint; keep the pass 3 round 17 and pass 4 round 15 pins.
- Test: `scripts/test/test_pickaxe_feel_pass6_round18.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 19: Teleport look reset

- Fault: A teleport jump skipped motion sampling but kept the old torso look, turn lead and run settle, so the next frame lerped from the far side.
- Fix: Reset st.lastTorsoLook, st.turnLead and st.runSettle when jumpDist exceeds teleportDist, keep the new attributes cleared and state reset, and keep the pass 5 round 17 pin.
- Test: `scripts/test/test_pickaxe_feel_pass6_round19.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 20: Pass 6 close-out

- Fault: Pass 6 had no single feel summary, no closed proof doc or ledger rows, and no final parity and scope guard.
- Fix: Set FEEL_PASS 6 in PickaxeCarry and PickaxeJuice, update feelSummary and both pass 6 ready prints, update the pass 2, pass 3, pass 4 and pass 5 round 20 pins, and record the close-out proof, ledger row, mirror parity and Studio Play checklist.
- Test: `scripts/test/test_pickaxe_feel_pass6_round20.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Close-out

- Set FEEL_PASS 6 in PickaxeCarry and PickaxeJuice; feelSummary now reports pass 6 and both carry and juice pass 6 ready prints are in place.
- Updated the pass 2, pass 3, pass 4 and pass 5 round 20 pins for FEEL_PASS 6, the pass 6 ready prints and the pass 6 summary text.
- Scope kept: SAVE-LOCK.md and Boofy 13 read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save and no publish. The 4 outside-lane world/map failures (test_map_pass3_round5 x3, test_map_pass5_round19 x1) were not touched.
- Map copies projects/hidden-gems/Client/PickaxeCarry.luau, projects/hidden-gems/Shared/PickaxeJuice.luau and projects/hidden-gems/Client/PickaxeJuiceClient.luau match BETA byte for byte.

## Studio Play checklist (owed on TahaLaptop)

- [ ] Sprint to walk and walk start: run settle dip (R1) and walk push dip (R2) read smooth on the shoulder carry.
- [ ] Turn, strafe and backpedal stops: turn exit counter-sway (R3), strafe stop settle (R4) and backpedal stop settle (R7) land without a snap.
- [ ] Moving and air landings: landing move cut (R5) and air strafe lean (R6) keep moving landings lighter and air steering alive.
- [ ] Moving idle drift: drift cut (R8) keeps idle drift from fighting the walk sway.
- [ ] Swing down, left, right: stage drop (R9), lean (R10) and lift (R11) blend timing differs by stage.
- [ ] Return hold while moving: shortened return hold (R12) does not pause behind moving legs.
- [ ] Three-hit streak: slash span (R13), impact bar tint (R14), spark size (R15), impact hold (R16) and slash tail alpha (R17) build with the streak.
- [ ] Unequip mid-hit and teleport: unequip clears the hit window, frame, bar and tint (R18); teleport resets look, turn lead and run settle (R19).
- [ ] Confirm the locked contract in Play: three hits per click, three-swing pattern, bare hand nothing, no trail/aura/flash on the tool.

## Final checks

- Pickaxe tests: Ran 683 tests, OK (skipped=223).
- Full suite at close-out: Ran 4335 tests, FAILED (failures=1, errors=3, skipped=1838); all 4 are outside lane in the world/map lane (test_map_pass3_round5 x3 and test_map_pass5_round19 x1) and were not touched.
- Ledger: 20 pass 6 rows with round hashes, all TEST ONLY.
- Mirrors: PickaxeCarry.luau, PickaxeJuice.luau and PickaxeJuiceClient.luau byte-identical between BETA and map.
- Maintain check, proof_ledger check, queue_check and baseline verify pass.
