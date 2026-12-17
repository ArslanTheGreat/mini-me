# Pickaxe feel audit pass 3 (v794 baseline)

Owner: pickaxe lane (Buffy). Baseline: v794 restore on current main (started from pass 2 tip `33cab67c`, merged with other lanes before push).
Pass 2 proof: [PICKAXE-AUDIT-PASS2.md](PICKAXE-AUDIT-PASS2.md); research: [PICKAXE-FEEL-RESEARCH.md](PICKAXE-FEEL-RESEARCH.md).
Every round is **TEST ONLY**: 0 Studio Play frames from this cloud VM, no save, no publish. Locked contract kept: R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15; one hit per click, three-swing pattern, bare hand nothing, 30 fps, 20 frames, contact frame 7 (`7/30 s`), trail/aura/flash false, no tool trail/aura/pointlight/attachment.

## Round 01 — strafe lean on the shoulder carry
- Fault: strafing did not move the shoulder carry, so the pickaxe stayed rigid and upright while the player stepped sideways.
- Fix: adds STRAFE_SPEED 3, STRAFE_LEAN 0.09, STRAFE_BEND 0.05 and STRAFE_BLEND 0.12; motionNow reads torso-lateral speed into smoothed strafe; feelPose adds side offset and opposite head bend scaled by carry weight; carryBasis applies clamped side and bend; HG_PickCarryStrafe is published and cleared.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round01.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 02 — backpedal pulls the carry inward
- Fault: walking backward left the pickaxe at the same depth as forward walking, so the carry did not read as a pull toward the chest.
- Fix: adds BACK_SPEED 3, BACK_PULL 0.08 and BACK_BLEND 0.14; motionNow reads torso-forward speed into smoothed backpedal; feelPose adds a clamped pull toward the chest scaled by carry weight; carryBasis subtracts pull from the shoulder depth; HG_PickCarryBack is published and cleared.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round02.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 03 — turn lag banks the carry
- Fault: turning left the shoulder carry fixed in torso space, so the pickaxe snapped with the body instead of banking and letting the head lag behind.
- Fix: adds TURN_SPEED 120, TURN_SWAY 0.06, TURN_HEAD 0.05 and TURN_BLEND 0.16; motionNow reads torso yaw change from the last torso look into smoothed turn; feelPose adds bank offset and opposite head lag scaled by carry weight; HG_PickCarryTurn is published and cleared.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round03.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 04 — sharp pivot dips the carry
- Fault: a sharp stationary turn kept the pickaxe high and loose instead of planting it near the shoulder for the pivot.
- Fix: adds PIVOT_AT 45, PIVOT_DIP 0.025 and PIVOT_BLEND 0.10; motionNow reads rapid yaw while nearly still into smoothed pivot; feelPose adds a dip scaled by carry weight; carryBasis subtracts the clamped dip from shoulder lift; HG_PickCarryPivot is published and cleared.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round04.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 05 — strafe steps add side sway and bob
- Fault: sideways steps kept the same vertical walk bob as forward walking, so the shoulder carry did not rock with the step.
- Fix: adds STRAFE_SWAY 0.024, STRAFE_RATE 11.5 and STRAFE_BOB 0.018; feelPose adds a lateral step wave weighted by strafe magnitude and carry weight into side sway and lift bob.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round05.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 06 — air cuts strafe lean and step sway
- Fault: jumping kept the full strafe lean and lateral step sway, so the carry stayed tilted in the air instead of easing back.
- Fix: adds AIR_STRAFE_CUT 0.35; feelPose scales straight strafe side and bend by 1 - air * cut and removes the same fraction of strafe step bob while airborne.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round06.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 07 — deadzone stops carry jitter
- Fault: small torso drift and slow camera turns kept nudging the strafe lean and turn bank, so the carry shivered at rest.
- Fix: adds STRAFE_DEADZONE 0.6 and TURN_DEADZONE 6; motionNow zeroes strafe and turn targets inside the deadzones before smoothing so tiny motion never moves the carry.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round07.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 08 — yaw snap guard ignores teleports
- Fault: a respawn or teleport jump between torso looks could spike yaw rate and throw a false turn bank and pivot dip on the carry.
- Fix: adds TURN_SNAP_DEG 70; motionNow ignores any single-frame yaw step larger than 70 degrees so teleports and camera snaps never drive turn bank or pivot.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round08.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 09 — shared per-stage swing read rows
- Fault: the three swings had no shared row for sweep direction, afterglow, pop, core heat, impact hold or hit palette, so each effect guessed on its own.
- Fix: adds PickaxeJuice.STAGE_SWING rows down/left/right with sweep, afterglow, pop, core, frameHold, barWarm and hot colour, plus finite clamping PickaxeJuice.swingFeel(stage).
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round09.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 10 — slash sweep order follows the stage
- Fault: all three swings faded their slash segments in the same order, so the left diagonal did not sweep into the right diagonal.
- Fix: slash reads swingFeel(stage).sweep; the segment fade order flips for left so the left arc sweeps opposite to right while down keeps tail-to-head stagger.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round10.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 11 — stage slash afterglow and pop scale
- Fault: the slash kept one linger time and one pop scale for all three swings, so the left and right hits did not read quicker or heavier.
- Fix: slash reads swingFeel(stage).afterglow to scale its linger time and swingFeel(stage).pop to scale its spawn pop; left lands quicker with a smaller pop and right lingers longer with a bigger pop.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round11.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 12 — slash stage core heat uses a valid stage row
- Fault: slash read feel.hotMix before the stage block declared it, so the stage multiplier was lost at runtime and the slash core had no stage heat.
- Fix: moves the stage, feel and swing reads above the hot mix, adds swingFeel(stage).core to the slash hot mix with finite clamps, so the right diagonal burns warmest and the down opener stays coolest.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round12.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 13 — impact frame and bar hold scale by stage
- Fault: the impact frame and accent bar stayed on one fixed hold for all three swings, so the impact did not grow with the third hit or snap off quicker on the left.
- Fix: impactFrameFlash reads swingFeel(stage).frameHold and scales both the frame hold and the accent bar hold; left clears quicker, right holds longer.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round13.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 14 — spark core heat follows the stage row
- Fault: sparks used one hot mix for all three swings, so the third hit did not throw a hotter burst than the opener.
- Fix: sparks reads swingFeel(stage).core and folds the difference from the base spark hot mix into the burst heat with finite clamps.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round14.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 15 — shared hit palette tints slash and sparks
- Fault: slash and sparks each used one fixed warm white, so the hit colour did not follow the stage palette.
- Fix: adds PickaxeJuice.hitHot(stage) with finite RGB channel clamps from STAGE_SWING hot rows; slash and sparks use Juice.hitHot(stage) as their hot colour.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round15.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 16 — sparks leave in a staggered burst
- Fault: all twelve sparks started on the same frame, so the burst read as one flat star instead of a fan that follows the slash.
- Fix: adds sparkStagger 0.012; sparks launch through a token-guarded launch function delayed by index so the burst rolls out from the first spark to the last.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round16.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 17 — impact frame and bar share the hit palette
- Fault: the impact frame wash and accent bar used fixed colours that did not match the slash and spark palette, so the hit read as separate effects.
- Fix: impactFrameFlash uses Juice.hitHot(stage) for the frame wash tinted by swingFeel barWarm and for the accent bar colour, and resets the bar colour on clear and on frame end.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round17.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 18 — fast hits build shared streak heat
- Fault: consecutive fast hits used the same heat as a single slow hit, so the third swing did not feel hotter than the opener.
- Fix: adds hitStreakWindow 0.9, hitStreakStep 0.08 and hitStreakMax 0.24; onImpact tracks a streak capped at two steps and publishes hitHeat; slash and sparks add streak to hotMix and impact scale grows by 1 + streak * 0.6; clearLook resets the streak.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round18.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 19 — impact bar tween is cancelled on the next hit
- Fault: the impact bar tween was not tracked, so a quick second hit could inherit the old fade and vanish early.
- Fix: stores state.barTween, cancels any old bar tween before a new bar starts, and cancels and clears it on frame end and in clearLook.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round19.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 20 — pass 3 summary, proof doc, ledger rows, parity and scope
- Fault: pass 3 had no single ready summary, no closed proof document or ledger rows, and no final parity and scope guard.
- Fix: sets FEEL_PASS 3 in PickaxeCarry and PickaxeJuice, updates feelSummary and the carry and juice pass 3 ready prints, and guards BETA and map copies byte-identical with the locked contract and no .Transform, no R15, no trail, aura, flash, pointlight or attachment.
- Focused test: `scripts/test/test_pickaxe_feel_pass3_round20.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Close-out (TEST ONLY, 0 Studio Play frames)
- Baseline: v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, no save, no publish, `SAVE-LOCK.md` read only, Boofy read-only files and other lanes' files (NPC, world/HUD/map, floating cards) untouched.
- Locked contract kept: one hit per click, three-swing pattern, bare hand nothing, 30 fps, 20 frames, contact frame 7 (`7/30 s`), trail/aura/flash false, no tool trail/aura/pointlight/attachment.
- Rounds 1-8: shoulder carry through turning and strafing: strafe lean, backpedal pull, turn bank and head lag, sharp pivot dip, strafe step sway and bob, air cut, motion deadzones, yaw snap guard for teleports.
- Rounds 9-14: per-stage swing read: shared STAGE_SWING rows and `swingFeel`, left/right slash sweep order, stage afterglow and pop, slash stage core heat (with stage read before hot mix), stage impact frame and bar hold, stage spark core heat.
- Rounds 15-19: hit together: shared `hitHot` palette for slash, sparks, impact frame and accent bar; staggered spark burst; streak heat shared by slash, sparks and impact; tracked impact bar tween cancelled on the next hit.
- Round 20: FEEL_PASS 3, feelSummary, carry and juice pass 3 ready prints, BETA/map parity and locked contract scope guard.
- Ledger: 20 `pickaxe feel pass 3` rows, all TEST ONLY.
- Checks: all 20 focused tests failed first then passed; `test_pickaxe*.py` clean after the pass 3 updates; `maintain.py` mirror clean; `proof_ledger.py --check` clean; map copies byte-identical.

## Studio Play checklist owed on TahaLaptop (no frames from this cloud VM)
- [ ] Idle carry still sits on the right shoulder and breathes subtly; strafe left/right leans and bends the handle with the step; backpedal pulls it toward the chest.
- [ ] Turning left/right banks the pickaxe with head lag; sharp stationary pivot dips it near the shoulder and settles; small drift does not jitter the carry; teleport/respawn does not throw the carry.
- [ ] Jump/landing cuts strafe lean and step sway; check `HG_PickCarryStrafe`, `HG_PickCarryBack`, `HG_PickCarryTurn`, `HG_PickCarryPivot`.
- [ ] Three-swing read: down opener neutral; left diagonal sweeps the other way, lands quicker with a smaller pop; right diagonal lingers longer, burns hotter and pops bigger; check slash direction, afterglow, core colour and impact/spark heat.
- [ ] Hit together: slash, impact frame wash, accent bar and staggered sparks share the stage palette and streak heat on fast hits; rapid hits keep the bar alive; check no bar flicker and clean pooled reset.
- [ ] Locked contract on device: one hit per click, three-swing pattern, bare hand nothing, 30 fps/20 frames/contact frame 7, no trail/aura/pointlight/attachment on the tool, no `Right Shoulder.Transform`, no R15; death/unequip/respawn cleanup; mobile performance; pass 3 ready prints in Output.
- [ ] Save the Studio Play frames on TahaLaptop before any round is marked done. No save and no publish by this lane.
