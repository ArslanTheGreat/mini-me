# Pickaxe feel pass 8 audit (TEST ONLY)

- Pass 8 is TEST ONLY: 0 Studio Play frames; Studio Play checklist owed on TahaLaptop.
- Locked contract: one hit per click, three-swing pattern (down/left/right), bare hand nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), trail/aura/flash false, no trail/aura/pointlight/attachment on the tool. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
- Scope: SAVE-LOCK.md and Boofy read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save, no publish. Outside-lane world/map failures were not touched.

## Round 01: Run stop settle

- Fault: Stopping a sprint ended the sprint bob with no settle dip.
- Fix: Add RUN_STOP 0.018 and RUN_STOP_BLEND 0.12, detect the run target dropping below 0.05 from above 0.2 into st.runStop, dip the carry by it, expose runStop in the pose and HG_PickCarryRunStop, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass8_round01.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 02: Sprint head drop

- Fault: Sprinting added back lean but no extra head drop, so the shoulder carry held its head up too high.
- Fix: Add SPRINT_HEAD_DROP 0.010 and subtract run * sprintHeadDrop * carryWeight from headBack after the walk head drop.
- Test: `scripts/test/test_pickaxe_feel_pass8_round02.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 03: Strafe run lean boost

- Fault: Strafing at sprint speed used the same side lean as a walk strafe, so fast strafes read flat.
- Fix: Add STRAFE_RUN_LEAN 0.35 and add strafe * run * strafeRunLean * strafeLean * carryWeight to side after the strafe push accent.
- Test: `scripts/test/test_pickaxe_feel_pass8_round03.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 04: Turn run sway boost

- Fault: Turning at sprint speed used the same bank as a walk turn, so fast turns read weak.
- Fix: Add TURN_RUN_SWAY 0.4 and add turn * run * turnRunSway * turnSway * carryWeight to side after the turn bank and lag.
- Test: `scripts/test/test_pickaxe_feel_pass8_round04.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 05: Landing head dip

- Fault: Landing dipped the shoulder offset but the carry head stayed up, so the landing read stiff.
- Fix: Add LAND_HEAD 0.03 and subtract land * landHead * carryWeight from headLift after the landing dip.
- Test: `scripts/test/test_pickaxe_feel_pass8_round05.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 06: Air rise head set

- Fault: Rising in the air left the carry head flat while falling had a float, so the jump read one-sided.
- Fix: Add AIR_RISE_HEAD 0.02, compute rise from negative fall speed and subtract air * rise * airRiseHead * carryWeight from headBack after the air fall lift.
- Test: `scripts/test/test_pickaxe_feel_pass8_round06.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 07: Air walk cut

- Fault: Walking off a ledge kept the full walk bob in the air, so it fought the air tuck.
- Fix: Add AIR_WALK_CUT 0.5 and subtract walkWave * walkBob * pace * air * airWalkCut * carryWeight from lift after the carry weight fold.
- Test: `scripts/test/test_pickaxe_feel_pass8_round07.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 08: Landing strafe sway

- Fault: Landing while strafing had no side kick, so a side landing read as flat as a forward one.
- Fix: Add LAND_STRAFE_SWAY 0.012 and add land * strafe * landStrafeSway * carryWeight to side after the landing head dip.
- Test: `scripts/test/test_pickaxe_feel_pass8_round08.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 09: Stage drop return timing

- Fault: All three swings eased the drop back out at the same rate, so the return drop read flat.
- Fix: Add DROP_RETURN_STAGE { 1.0, 0.9, 1.1 } and dropReturnFor(stage) clamped to 0.8..1.2, scale dropBlend by it when target is not zero, and keep the pass 7 round 9 pin.
- Test: `scripts/test/test_pickaxe_feel_pass8_round09.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 10: Stage lean return timing

- Fault: All three swings eased the lean back out at the same rate, so the return lean read flat.
- Fix: Add LEAN_RETURN_STAGE { 1.0, 0.9, 1.1 } and leanReturnFor(stage) clamped to 0.8..1.2, scale leanBlend by it when target is not zero, and keep the pass 7 round 10 pin.
- Test: `scripts/test/test_pickaxe_feel_pass8_round10.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 11: Stage lift return timing

- Fault: All three swings eased the lift back out at the same rate, so the return lift read flat.
- Fix: Add LIFT_RETURN_STAGE { 1.0, 1.1, 0.9 } and liftReturnFor(stage) clamped to 0.8..1.2, scale liftBlend by it when target is not zero, and keep the pass 7 round 11 pin.
- Test: `scripts/test/test_pickaxe_feel_pass8_round11.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 12: Return hold back cut

- Fault: Backpedaling while returning kept the forward and strafe hold length, so back movement paused the return longer than it should.
- Fix: Add RETURN_HOLD_BACK_CUT 0.25 and shorten hold by clamp(1 - back * holdBackCut, 0.5, 1) after the strafe hold cut, keeping the pass 7 round 12 pin.
- Test: `scripts/test/test_pickaxe_feel_pass8_round12.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 13: Streak slash core

- Fault: Hit streak left the slash core at the base stage value, so the streak arc did not deepen its mid heat.
- Fix: Add PickaxeJuice.hitStreakCore(streak) clamped to 0..0.24 and 1.0..1.12, scale the slash core by it before the hot colour mix, and keep the pass 7 round 13 pins.
- Test: `scripts/test/test_pickaxe_feel_pass8_round13.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 14: Streak impact scale

- Fault: Hit streak left the impact frame scale at the base streak growth, so the frame did not grow further on late hits.
- Fix: Add PickaxeJuice.hitStreakScale(streak) clamped to 0..0.24 and 1.0..1.1, scale the impact frame scale by it before the impact token bump, and keep the pass 7 round 14 pins.
- Test: `scripts/test/test_pickaxe_feel_pass8_round14.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 15: Streak spark wave

- Fault: Hit streak kept the spark wave at the base amplitude, so the streak burst spread no wider.
- Fix: Add PickaxeJuice.hitStreakWave(streak) clamped to 0..0.24 and 1.0..1.3, widen waveAmp by it before sizeJitter, and keep the pass 7 round 15 pins.
- Test: `scripts/test/test_pickaxe_feel_pass8_round15.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 16: Streak slash tilt

- Fault: Hit streak kept the same slash tilt, so the streak arc did not sweep wider on the side swings.
- Fix: Add PickaxeJuice.hitStreakTilt(streak) clamped to 0..0.24 and 1.0..1.2, widen the slash tilt by it after the feel tilt, and keep the pass 7 round 16 pin.
- Test: `scripts/test/test_pickaxe_feel_pass8_round16.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 17: Streak impact bar height

- Fault: Hit streak held the impact bar at the base height, so late-streak bars stayed thin.
- Fix: Add PickaxeJuice.hitStreakBarHeight(streak) clamped to 0..0.24 and 1.0..1.2, scale barHeight by it before barSeconds, and keep the pass 7 round 17 pin.
- Test: `scripts/test/test_pickaxe_feel_pass8_round17.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 18: Detach tool cleanup

- Fault: Detaching cleared only the active tool attributes, so another pickaxe tool on the character could keep stale carry attributes.
- Fix: Clear attributes on every pickaxe tool in the character during both detach paths while keeping the pass 7 round 18 reset cleanup pin.
- Test: `scripts/test/test_pickaxe_feel_pass8_round18.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 19: Unequip slash cleanup

- Fault: Unequipping cancelled the impact window but left active slash and spark tweens running.
- Fix: Call clearLook in releaseTool before clearing state.tool so active slash and spark tweens cancel and reset, keeping the pass 7 round 19 bar cleanup pins.
- Test: `scripts/test/test_pickaxe_feel_pass8_round19.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Round 20: Pass 8 close-out

- Fault: Pass 8 had no single feel summary, no closed proof doc or ledger rows, and no final parity and scope guard.
- Fix: Set FEEL_PASS 8 in PickaxeCarry and PickaxeJuice, update feelSummary and both pass 8 ready prints, update the pass 2, pass 3, pass 4, pass 5, pass 6 and pass 7 round 20 pins, and record the close-out proof, ledger row, mirror parity and Studio Play checklist.
- Test: `scripts/test/test_pickaxe_feel_pass8_round20.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.

## Close-out

- Set FEEL_PASS 8 in PickaxeCarry and PickaxeJuice; feelSummary now reports pass 8 and both carry and juice pass 8 ready prints are in place.
- Updated the pass 2, pass 3, pass 4, pass 5, pass 6 and pass 7 round 20 pins for FEEL_PASS 8, the pass 8 ready prints and the pass 8 summary text.
- Scope kept: SAVE-LOCK.md and Boofy 13 read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save and no publish. Outside-lane world/map failures were not touched.
- Map copies projects/hidden-gems/Client/PickaxeCarry.luau, projects/hidden-gems/Shared/PickaxeJuice.luau and projects/hidden-gems/Client/PickaxeJuiceClient.luau match BETA byte for byte.

## Studio Play checklist (owed on TahaLaptop)

- [ ] Sprint and walk stops, starts and moves: run stop (R1), sprint head (R2), strafe run lean (R3), turn run sway (R4), walk lean/stop and walking bob read smooth.
- [ ] Landings and air: landing head dip (R5), air rise head (R6), air walk cut (R7) and landing strafe sway (R8) read clean.
- [ ] Swing down, left, right: return timing for drop (R9), lean (R10) and lift (R11) differ by stage; return hold cuts with backpedal (R12).
- [ ] Three-hit streak: slash core (R13), impact scale (R14), spark wave (R15), slash tilt (R16) and impact bar height (R17) build with the streak.
- [ ] Unequip and respawn: detach clears every pickaxe tool (R18); unequip calls clearLook to cancel slash and spark tweens (R19).
- [ ] Confirm the locked contract in Play: three hits per click, three-swing pattern, bare hand nothing, no trail/aura/flash on the tool.

## Final checks

- Pickaxe tests: Ran 723 tests, OK (skipped=223).
- Full suite at close-out: Ran 4467 tests, FAILED (failures=1, errors=3, skipped=1855); all 4 are outside lane in the world/map lanes (test_map_pass3_round5 x3 and test_map_pass8_round10 x1) and were not touched.
- Ledger: 20 pass 8 rows with round hashes, all TEST ONLY.
- Mirrors: PickaxeCarry.luau, PickaxeJuice.luau and PickaxeJuiceClient.luau byte-identical between BETA and map.
- Maintain check, proof_ledger check, queue_check and baseline verify pass.
