# Pickaxe feel audit pass 4 (v794 baseline)

Owner: pickaxe lane (Buffy). Baseline: v794 restore on current main (started from pass 3 tip `130d907e`, merged with other lanes before push).
Pass 3 proof: [PICKAXE-AUDIT-PASS3.md](PICKAXE-AUDIT-PASS3.md); research: [PICKAXE-FEEL-RESEARCH.md](PICKAXE-FEEL-RESEARCH.md).
Every round is **TEST ONLY**: 0 Studio Play frames from this cloud VM, no save, no publish. Locked contract kept: R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15; one hit per click, three-swing pattern, bare hand nothing, 30 fps, 20 frames, contact frame 7 (`7/30 s`), trail/aura/flash false, no tool trail/aura/pointlight/attachment.

## Round 01 — Landing dip
- Fault: Landing added no dip at all: the shoulder carry snapped flat on touchdown, so drops and jumps read weightless.
- Fix: Add LAND_DIP 0.06 and LAND_RECOVER 0.22, track wasAir in motionNow, ease st.land back to 0 after touchdown, fold land * landDip * carryWeight into dip, expose land in the pose and HG_PickCarryLand, and clear it on detach.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round01.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 02 — Landing rebound
- Fault: Landing dip only fell and never gave back lift, so the tool stuck low after touchdown.
- Fix: Add LAND_REBOUND 0.022 and add sin(land * pi) * landRebound * carryWeight to lift after the dip so the carry settles through a small overshoot.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round02.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 03 — Acceleration lag
- Fault: The carry only reacted to steady speed, so starting and stopping snaps jerked the pickaxe with the torso.
- Fix: Add ACCEL_SPEED 24, ACCEL_SWAY 0.03, ACCEL_BLEND 0.12, ACCEL_DEADZONE 4, track lastSpeed and smoothed st.accel in motionNow, shift back by accel * accelSway * carryWeight, expose accel in the pose and HG_PickCarryAccel, and clear it on detach.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round03.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 04 — Idle drift
- Fault: Standing still froze the carry in place, so the shoulder read posed instead of alive.
- Fix: Add IDLE_DRIFT 0.018, IDLE_DRIFT_RATE 0.7, IDLE_DRIFT_BEND 0.012 and feed slow sin/cos drift into side and bend scaled by carryWeight.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round04.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 05 — Sprint blend
- Fault: Sprint ramped on the same fast walk blend, so the carry snapped into the sprint pose.
- Fix: Add RUN_BLEND 0.20 and smooth st.run with its own runBlend instead of the walk blend; update the pass 2 round 3 pin to the new line.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round05.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 06 — Landing hold
- Fault: The landing dip started recovering on the same frame it hit, so the compression never registered.
- Fix: Add LAND_HOLD 0.06, count st.landHold while st.land is active, and only start easing st.land back after the hold elapses.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round06.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 07 — Speed-scaled bob rates
- Fault: Walk and sprint bob rates stayed fixed, so the cadence stopped tracking how fast the player actually moved.
- Fix: Add WALK_RATE_SPEED 0.35 and SPRINT_RATE_SPEED 0.25 and scale walkRate by pace and sprintRate by run before the waves are computed.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round07.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 08 — Return rhythm
- Fault: Every swing returned to the shoulder at the same pace, so left and right diagonals lost their timing identity.
- Fix: Add RHYTHM_RETURN { 1.0, 0.94, 1.06 } and returnRhythmFor(stage) clamped to 0.85..1.25, scale the softened return pull by rhythmReturn in step, and update the pass 2 round 6 pin.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round08.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 09 — Return hold per stage
- Fault: All three swings waited the same beat after HG_SwingDone, so left and right diagonals returned on the same rhythm.
- Fix: Add RETURN_HOLD_STAGE { 0.04, 0.03, 0.055 } and returnHoldFor(stage) clamped to 0.01..0.12, use it for the return hold in step, and update the pass 2 round 19 pin.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round09.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 10 — Eased weight curve
- Fault: The carry blend used a cubic smoothstep with an abrupt shoulder at both ends, so the pickaxe snapped at the start and stop of the blend.
- Fix: Add easeWeight(weight) using the quintic smootherstep clamped to 0..1, use it in step for eased, and update the pass 2 round 5 pin.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round10.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 11 — Release urgency
- Fault: The later diagonals started their release with the same pull as the opener, so the combo did not build urgency.
- Fix: Add RELEASE_URGENCY { 1.0, 1.06, 1.14 } and releaseUrgencyFor(stage) clamped to 0.9..1.25, multiply offExtra by urgency in step, and keep the pass 2 release and rhythm pins.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round11.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 12 — Swing drop per stage
- Fault: All three swings left the shoulder at the same height, so left and right diagonals lacked a deeper swing drop.
- Fix: Add SWING_DROP { 0, 0.012, 0.022 } and DROP_BLEND 0.10, swingDropFor(stage) clamped to 0..0.05, smooth st.drop toward the stage drop while swinging, pull lift down by swingDrop * carryWeight, expose drop in the pose and HG_PickCarryDrop, and initialize st.drop.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round12.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 13 — Streak reach
- Fault: Hit streak heat brightened sparks but never pushed them further, so the hit moment did not grow across a combo.
- Fix: Add PickaxeJuice.hitStreakReach(streak, base) clamped to 0..0.24 and 1.2..3.4, and use it for spark reach in PickaxeJuiceClient.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round13.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 14 — Streak bar width
- Fault: The impact accent bar kept the same width during a hit streak, so the frame did not read hotter on follow-up hits.
- Fix: Add PickaxeJuice.hitStreakBar(streak, width) clamped to 0..0.24 and 0.2..0.95, and widen the impact bar with it in PickaxeJuiceClient.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round14.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 15 — Streak pitch
- Fault: Hit sounds stayed at the same flat pitch through a streak, so rapid hits did not lift.
- Fix: Add PickaxeJuice.hitStreakPitch(streak) clamped to 0..0.24 and 1.0..1.12, multiply the hit sound pitch by it in PickaxeJuiceClient, and update the pass 2 round 16 reach pin.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round15.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 16 — Streak afterglow
- Fault: Slash linger stayed the same during a hit streak, so the streak did not extend the arc.
- Fix: Add PickaxeJuice.hitStreakAfterglow(streak) clamped to 0..0.24 and 1.0..1.14, and multiply slash seconds by it after the stage afterglow.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round16.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 17 — Streak warmth
- Fault: The impact frame tint ignored streak heat after the scale boost, so follow-up hits stayed the same temperature.
- Fix: Add PickaxeJuice.hitStreakWarm(streak) clamped to 0..0.24 and 0..0.42, add it to impact frame warmth, and update the pass 3 round 17 warm pin.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round17.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 18 — Equip cleanup
- Fault: Re-equipping could leave carry attributes from an earlier hold or death on the character until the next step.
- Fix: Call clearAttributes(character, tool) in attach before the new state table so each new pickaxe session starts with clean carry attributes and fresh pass 4 state fields.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round18.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 19 — Detach and reset cleanup
- Fault: HG_PickCarryDrop was never cleared on detach, death or respawn, so a stale swing drop attribute could survive a life change.
- Fix: Clear HG_PickCarryDrop in clearAttributes so detach, reset, death and respawn remove every pass 4 carry attribute.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round19.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 20 — Pass 4 close-out
- Fault: The carry and hit feel pass ended without a pass 4 summary, ready print, close-out proof or Studio Play checklist.
- Fix: Set FEEL_PASS 4 in PickaxeCarry and PickaxeJuice, update feelSummary and both pass 4 ready prints, update the pass 2 and pass 3 round 20 pins, and record the close-out proof, ledger row, mirror parity and Studio Play checklist.
- Focused test: `scripts/test/test_pickaxe_feel_pass4_round20.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).


## Close-out

- Pass 4 is TEST ONLY: 20 fresh rounds, each a failing test first, a real fix, a passing focused test, proof here, a ledger row, and a commit pushed to main after merging origin/main. 0 Studio Play frames.
- Locked contract kept: one hit per click, three-swing pattern (down/left/right), bare hand nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), trail/aura/flash false, no trail/aura/pointlight/attachment on the tool. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
- Scope kept: SAVE-LOCK.md and Boofy 13 read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save and no publish.
- Map copies projects/hidden-gems/Client/PickaxeCarry.luau, projects/hidden-gems/Shared/PickaxeJuice.luau and projects/hidden-gems/Client/PickaxeJuiceClient.luau match BETA byte for byte.
- Helper scripts used for proof, merge and ledger updates are untracked and removed after close-out.

## Studio Play checklist (owed on TahaLaptop)

- [ ] Equip the pickaxe and stand still: carry drifts slowly on two axes (R4).
- [ ] Walk, stop, start and sprint: speed-scaled bob rates (R7), sprint blend (R5) and accel lag (R3) read smoothly.
- [ ] Jump and land: landing dip, hold and rebound (R1, R2, R6) compress and settle the shoulder carry.
- [ ] Swing down, left, right: return rhythm, return hold, release urgency and swing drop differ per stage (R8, R9, R11, R12).
- [ ] Hit a seam three times: sparks reach, impact bar width, hit sound pitch, slash afterglow and impact warmth build with the streak (R13-R17).
- [ ] Unequip, die and respawn: carry attributes HG_PickCarryLand, HG_PickCarryAccel and HG_PickCarryDrop clear and re-equip starts clean (R18, R19).
- [ ] Confirm the locked contract in Play: three-swing pattern, bare hand nothing, no trail/aura/flash on the tool.

## Final checks

- Pickaxe tests: 643 OK (skipped=223).
- Full suite at merge e3ed6bb9: Ran 4199 tests, FAILED (errors=3, skipped=1825); all 3 errors are outside lane in test_map_pass3_round5 layoutFilters pin after map merges.
- Ledger: 20 pass 4 rows with round hashes, all TEST ONLY.
- Mirrors: PickaxeCarry.luau, PickaxeJuice.luau and PickaxeJuiceClient.luau byte-identical between BETA and map.
