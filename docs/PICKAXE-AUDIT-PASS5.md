# Pickaxe feel pass 5 audit (TEST ONLY)

- Pass 5 is TEST ONLY: 0 Studio Play frames; Studio Play checklist owed on TahaLaptop.
- Locked contract: one hit per click, three-swing pattern (down/left/right), bare hand nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), trail/aura/flash false, no trail/aura/pointlight/attachment on the tool. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
- Scope: SAVE-LOCK.md and Boofy read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save, no publish.

## Round 01: Motion shift dip

- Fault: Idle, walk and sprint transitions changed the carry pose with no transition beat, so the shoulder still snapped between motion states.
- Fix: Add SHIFT_DIP 0.018 and SHIFT_BLEND 0.09, detect walk/sprint target changes in motionNow into a decaying st.shift, fold shift * shiftDip * carryWeight into dip, expose shift in the pose and HG_PickCarryShift, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass5_round01.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 02: Turn lead anticipation

- Fault: Turns at speed only leaned after the turn built, so the carry felt reactive instead of leading the turn.
- Fix: Add TURN_LEAD 0.03 and TURN_LEAD_BLEND 0.08, track st.turnLead from yaw speed above turnAt in motionNow, lift the carry by turnLead * carryWeight, expose turnLead in the pose and HG_PickCarryTurnLead, and reset the field in attach.
- Test: `scripts/test/test_pickaxe_feel_pass5_round02.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 03: Strafe flip accent

- Fault: Reversing strafe changed the lean with no reversal beat, so direction flips read flat.
- Fix: Add STRAFE_FLIP 0.022 and STRAFE_FLIP_BLEND 0.08, detect strafe sign reversals in motionNow into decaying st.strafeFlip, add the flip accent to side, expose flip in the pose and HG_PickCarryFlip, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass5_round03.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 04: Fall-scaled landing

- Fault: Every landing used the same dip depth, so drops from high jumps read the same as a short hop.
- Fix: Add LAND_FALL_MAX 22 and LAND_FALL_BOOST 0.35, record peak descent speed while airborne, compute st.landBoost on touchdown, scale landDrop by it, expose landBoost in the pose and HG_PickCarryLandBoost, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass5_round04.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 05: Backpedal start accent

- Fault: Starting a backpedal pulled the carry back with no start beat, so the reversal from forward to back read abruptly.
- Fix: Add BACK_START 0.02 and BACK_START_BLEND 0.10, detect backpedal start in motionNow into decaying st.backStart, lift the carry by it, expose backStart in the pose and HG_PickCarryBackStart, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass5_round05.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 06: Pivot release recovery

- Fault: Pivot dip reset at the same blend as the dip itself, so turning back out popped the dip away.
- Fix: Add PIVOT_RECOVER 0.16, use pivotRecover while st.pivot eases down and pivotBlend while it rises, and keep the pose and attributes unchanged.
- Test: `scripts/test/test_pickaxe_feel_pass5_round06.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 07: Air fall float

- Fault: Falling carried the same tuck as rising, so a long drop read stiff instead of floating.
- Fix: Add AIR_FALL 0.025 and add air * fall * airFall * carryWeight to lift using the descent speed recorded in motionNow.
- Test: `scripts/test/test_pickaxe_feel_pass5_round07.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 08: Idle move cut

- Fault: Idle breathing kept its full amplitude while walking and sprinting, so it fought the walk bob.
- Fix: Add IDLE_MOVE_CUT 0.6 and fade idle breath by clamp(1 - (pace + run) * idleMoveCut, 0.2, 1) before the walk bob is built.
- Test: `scripts/test/test_pickaxe_feel_pass5_round08.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 09: Stage return blend

- Fault: The return to shoulder used one blend for all three swings, so left and right diagonals returned with the same weight.
- Fix: Add RETURN_BLEND_STAGE { 1.0, 0.92, 1.12 } and returnBlendFor(stage) clamped to 0.85..1.25, blend the return with returnBlend * stageReturn, and update the pass 2 round 6 pin.
- Test: `scripts/test/test_pickaxe_feel_pass5_round09.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 10: Weight snap floor

- Fault: The carry lingered just short of weight 1 after a return, so the shoulder kept a tiny residual blend.
- Fix: Add WEIGHT_SNAP 0.12 and snap st.weight to 1 when a returning carry is within the floor of full weight.
- Test: `scripts/test/test_pickaxe_feel_pass5_round10.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 11: Stage swing lean

- Fault: All three swings leaned the shoulder carry the same way, so left and right diagonals lacked a side lean.
- Fix: Add STAGE_LEAN { 0, -0.012, 0.012 } and LEAN_BLEND 0.09, swingLeanFor(stage) clamped to -0.03..0.03, smooth st.swingLean while swinging, add lean to side, expose lean in the pose and HG_PickCarryLean, and reset the field in attach.
- Test: `scripts/test/test_pickaxe_feel_pass5_round11.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 12: Stage swing lift

- Fault: All swings left the shoulder at one height with no per-stage loft, so left and right diagonals lacked a small lift.
- Fix: Add STAGE_LIFT { 0, -0.006, 0.010 } and SWING_LIFT_BLEND 0.08, swingLiftFor(stage) clamped to -0.02..0.02, smooth st.swingLift while swinging, add lift to the pose, expose swingLift in the pose and HG_PickCarrySwingLift, and reset the field in attach.
- Test: `scripts/test/test_pickaxe_feel_pass5_round12.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 13: Streak spark stagger

- Fault: Streak heat did not tighten the spark burst, so follow-up hits scattered as loosely as the first hit.
- Fix: Add PickaxeJuice.hitStreakStagger(streak) clamped to 0..0.24 and 0.6..1.0, scale the spark stagger by it in PickaxeJuiceClient, and update the pass 3 round 16 pin.
- Test: `scripts/test/test_pickaxe_feel_pass5_round13.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 14: Streak impact glow

- Fault: Streak heat kept the same impact frame opacity, so the frame did not read brighter on follow-up hits.
- Fix: Add PickaxeJuice.hitStreakGlow(streak) clamped to 0..0.24 and 0..1, raise impact frame opacity by glow * 0.08 in PickaxeJuiceClient, and update the pass 1 round 12 pin.
- Test: `scripts/test/test_pickaxe_feel_pass5_round14.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 15: Streak hot scale

- Fault: Streak heat added a flat amount to slash heat, so follow-up hits did not scale the hot core further.
- Fix: Add PickaxeJuice.hitStreakHot(streak) clamped to 0..0.24 and 1.0..1.25, multiply slash hotMix by it after the flat streak add in PickaxeJuiceClient.
- Test: `scripts/test/test_pickaxe_feel_pass5_round15.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 16: Streak spark lift

- Fault: Hit streak left the spark spray angle unchanged, so follow-up hits did not rise more.
- Fix: Add PickaxeJuice.hitStreakSparkUp(streak) clamped to 0..0.24 and 1.0..1.3, lift the spark up bias by it in PickaxeJuiceClient.
- Test: `scripts/test/test_pickaxe_feel_pass5_round16.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 17: Streak hit volume

- Fault: Hit sound volume stayed flat through a streak, so rapid hits did not gain weight in the ear.
- Fix: Add PickaxeJuice.hitStreakVolume(streak) clamped to 0..0.24 and 1.0..1.2, and scale hit sound volume by it in PickaxeJuiceClient.
- Test: `scripts/test/test_pickaxe_feel_pass5_round17.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 18: Death and respawn cleanup

- Fault: Death and respawn cleared the streak but kept the slash slot cursor and impact frame rate limit from the last life.
- Fix: Reset state.nextSlash to 0 and clear impactTimes in clearLook so death and respawn start with a clean hit window; update the pass 3 round 4 pivot blend pin.
- Test: `scripts/test/test_pickaxe_feel_pass5_round18.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 19: Teleport guard and cleanup

- Fault: A teleport or respawn move could read as a huge speed spike and fire walk, sprint and air carry motion.
- Fix: Add TELEPORT_DIST 60 and skip the motion sample when the torso jump exceeds it; verify all pass 5 carry attributes clear and attach resets every pass 5 state field.
- Test: `scripts/test/test_pickaxe_feel_pass5_round19.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 20: Pass 5 close-out

- Fault: The carry transition and hit feel pass ended without a pass 5 summary, ready prints, close-out proof or Studio Play checklist.
- Fix: Set FEEL_PASS 5 in PickaxeCarry and PickaxeJuice, update feelSummary and both pass 5 ready prints, update the pass 2, pass 3 and pass 4 round 20 pins, and record the close-out proof, ledger row, mirror parity and Studio Play checklist.
- Test: `scripts/test/test_pickaxe_feel_pass5_round20.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Close-out

- Pass 5 is TEST ONLY: 20 fresh rounds, each a failing test first, a real fix, a passing focused test, proof here, a ledger row, and a commit pushed to main after merging origin/main. 0 Studio Play frames.
- Locked contract kept: one hit per click, three-swing pattern (down/left/right), bare hand nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), trail/aura/flash false, no trail/aura/pointlight/attachment on the tool. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
- Scope kept: SAVE-LOCK.md and Boofy 13 read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save and no publish. The 3 test_map_pass3_round5 errors are world lane and were not touched.
- Map copies projects/hidden-gems/Client/PickaxeCarry.luau, projects/hidden-gems/Shared/PickaxeJuice.luau and projects/hidden-gems/Client/PickaxeJuiceClient.luau match BETA byte for byte.

## Studio Play checklist (owed on TahaLaptop)

- [ ] Idle to walk to sprint transitions: motion shift dip (R1) and idle breath fade (R8) read smooth.
- [ ] Turns and strafes: turn lead lift (R2), strafe flip accent (R3), pivot recover (R6) and backpedal start (R5) read clean.
- [ ] Jump, fall and land: air fall float (R7) and fall-scaled landing dip (R4) settle the shoulder carry.
- [ ] Swing down, left, right: return blend (R9), weight snap (R10), stage lean (R11) and stage lift (R12) differ by stage.
- [ ] Hit a seam three times: spark stagger (R13), impact glow (R14), slash heat (R15), spark lift (R16) and hit volume (R17) build with the streak.
- [ ] Die, respawn and teleport: hit window and slash slot reset (R18), carry attributes clear (R19) and the teleport guard (R19) skips motion spikes.
- [ ] Confirm the locked contract in Play: three-swing pattern, bare hand nothing, no trail/aura/flash on the tool.

## Final checks

- Pickaxe tests: Ran 663 tests, OK (skipped=223).
- Full suite at close-out: Ran 4250 tests, FAILED (failures=1, errors=3, skipped=1825); all 4 are outside lane in the world/map lane (test_map_pass3_round5 x3 and test_map_pass5_round19 x1) and were not touched.
- Ledger: 20 pass 5 rows with round hashes, all TEST ONLY.
- Mirrors: PickaxeCarry.luau, PickaxeJuice.luau and PickaxeJuiceClient.luau byte-identical between BETA and map.
