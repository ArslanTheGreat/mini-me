# Pickaxe feel audit pass 2 (v794 baseline)

Owner: pickaxe lane (Buffy). Baseline: v794 restore on current main (started at `61fd63c4`, merged with other lanes before push).
Pass 1 research: [PICKAXE-FEEL-RESEARCH.md](PICKAXE-FEEL-RESEARCH.md); pass 1 proof: [PICKAXE-AUDIT-PASS1.md](PICKAXE-AUDIT-PASS1.md).
Every round is **TEST ONLY**: the Studio bridge is unreachable from this cloud VM, so there are 0 Studio Play frames and no side-by-side Play comparison. The locked pickaxe contract is kept: R6 only, joint C0 only, never the shoulder joint transform, no R15, one hit per click, three-swing pattern (straight down, left diagonal, right diagonal), bare hand does nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), `PickaxeJuice.CONFIG.trail = false`, `aura = false`, `flash = false`, no trail/aura/pointlight/attachment on the tool.

## Round 01 — idle carry breathing
- Fault: the shoulder carry was a frozen pose while standing still.
- Fix: adds IDLE_BREATH 0.012 and IDLE_RATE 1.8, a finite PickaxeCarry.idleLift sine, feelPose returning the idle lift, carryBasis applies clamped lift/back/head offsets to the shoulder sling, and step feeds the pose into HGGrip.C0.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round01.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 02 — walk carry bob and sway
- Fault: walking left the shoulder sling rigid instead of bobbing with the body.
- Fix: adds WALK_SPEED 2, WALK_BOB 0.035, WALK_SWAY 0.028, WALK_RATE 9.5 and MOTION_BLEND 0.14; motionNow measures planar torso travel from the last torso position, smooths pace/run/air; feelPose adds walk bob, back sway and head sway; step writes HG_PickCarryMotion and HG_PickCarryPace and clears them on cleanup.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round02.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 03 — sprint carry lean and faster bob
- Fault: sprinting used the same slow bob and upright head as walking.
- Fix: adds SPRINT_SPEED 18, SPRINT_BOB 0.055, SPRINT_RATE 13.0, SPRINT_LEAN 0.06 and SPRINT_HEAD -0.055; motionNow smooths run from speed above sprint threshold; feelPose adds faster bob, stronger back lean and lowered head scaled by run.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round03.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 04 — jump carry tuck
- Fault: jumping kept the carry pose upright and loose instead of tucking the pickaxe near the shoulder.
- Fix: adds AIR_TUCK 0.10, AIR_HEAD 0.08 and AIR_BLEND 0.16; motionNow detects Jumping/Freefall states or fast vertical rise and smooths air; feelPose tucks the handle down and back and tilts the head while airborne, landing eases back.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round04.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 05 — fast off shoulder before contact
- Fault: the pickaxe took the full 0.2 s carry blend to leave the shoulder, so it could still be on the shoulder close to contact frame 7.
- Fix: adds OFF_BLEND_SECONDS 0.12 and an extra off-shoulder release step capped at half the off blend per frame; at 60 fps the carry weight reaches grip in about 7 frames (0.12 s) before contact at 7/30 s; the pinned 0.2 s blend lines stay.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round05.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 06 — softer clean return to shoulder
- Fault: returning to the shoulder used the same snap rate as leaving it and could read abrupt after the follow-through.
- Fix: adds RETURN_BLEND_SECONDS 0.24 and softens the return weight step by blend/returnBlend so the pickaxe eases back over about 0.24 s while the off-shoulder release stays fast.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round06.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 07 — carry pose scales with blend weight
- Fault: idle, walk, sprint and jump offsets kept bobbing while the pickaxe was off the shoulder during a swing.
- Fix: feelPose scales lift, back, head lift and head back by the clamped carry blend weight and returns weight; the swing leaves the pose quiet and the carry breath fades in without a pop.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round07.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 08 — three-swing release rhythm
- Fault: stages 2 and 3 left the shoulder at the same speed as the straight-down opener, so the three-swing rhythm did not build.
- Fix: adds RHYTHM_RELEASE { 1.0, 1.08, 1.16 } and rhythmFor(stage) with finite clamp; step reads HG_ComboStage or HG_SwingStage, scales the off-shoulder release by stage rhythm, publishes HG_PickCarryStage and clears it on cleanup.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round08.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 09 — shared three-swing stage feel table
- Fault: the three swings had no shared feel rows for slash shape, spark bias, impact scale or bar width.
- Fix: adds PickaxeJuice.STAGE_FEEL with down/left/right rows and a finite clamping PickaxeJuice.stageFeel(stage) helper; down is baseline, left adds tilt and left spark bias, right adds radius, length, thickness, hot mix, impact scale and bar width.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round09.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 10 — slash per-stage shape and tilt
- Fault: all three swings drew the same slash span, radius, length and thickness, so the three-swing rhythm did not read in the arc.
- Fix: slash reads Juice.stageFeel(stage), scales the span, radius, length and thickness per stage, adds the stage extraTilt to the pinned -25/+25 tilt, and sizes each arc part from the stage values.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round10.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 11 — slash hot core and tapered arc
- Fault: the slash was one flat tier colour and one uniform thickness from tail to head.
- Fix: adds slashTaper 0.55 and slashHotMix 0.45, a finiteNumber helper, a warm hot colour mixed by stage and segment, and a tapered thickness from head to tail; the pinned arc.Color = safeColour line stays as the base before the hot mix.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round11.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 12 — slash stagger sweep and tail alpha
- Fault: the slash faded all seven arc segments at once with one transparency, so it read as a flat ribbon instead of a sweep.
- Fix: adds slashStagger 0.012 and slashTailAlpha 0.38; each arc segment starts dimmer toward the tail and begins its fade slightly after the segment before it under the slot token, while the pinned 0.08 alpha base line stays.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round12.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 13 — impact frame stage intensity
- Fault: the impact frame had one brightness, contrast and colour for all three swings.
- Fix: impactFrameFlash reads HG_ImpactStage or HG_ComboStage, clamps 1..3, reads Juice.stageFeel impactScale, scales brightness, contrast and saturation with finite clamps, warms the frame colour on heavier stages, and restores the base colour on timer end or clearLook.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round13.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 14 — impact frame accent bar
- Fault: the impact frame was only a full-screen wash with no sharp accent line to sell the hit.
- Fix: adds impactBar true, impactBarSeconds 0.14, impactBarHeight 0.012, impactBarWidth 0.72 and impactBarColour; creates one pooled HG_ImpactFrameBar Frame in the juice HUD, shows it on hit with stage width, scales it out and fades it under Juice.on, and hides it on timer end and clearLook.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round14.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 15 — sparks follow three-swing bias
- Fault: sparks burst in the same random cone for all three swings, so the left and right diagonals did not read in the burst.
- Fix: sparks reads the stage attribute, reads Juice.stageFeel sparkBias and sparkUp, clamps both, and bends every spark direction left on stage 2 and right on stage 3 with stage upward fan.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round15.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 16 — spark hot core and spin
- Fault: sparks were flat one-colour streaks with no hot start and no spin.
- Fix: adds sparkHotMix 0.55 and sparkSpinDeg 95; each spark starts blended toward warm white by index, tweens its Color back to the tier glow, and rotates around its flight direction to the end CFrame.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round16.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 17 — spark burst wave shape and varied sizes
- Fault: all twelve sparks started at the same radius with the same size, so the burst looked like a uniform star.
- Fix: adds sparkWave 0.10 and sparkSizeJitter 0.35; each spark gets a three-way wave offset, a deterministic size scale from about 0.825 to 1.175, and a matching start distance.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round17.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 18 — slash pop scale pulse
- Fault: the slash appeared at full size and only faded, so it lacked a quick pop on spawn.
- Fix: adds slashScaleFrom 1.12; each slash segment spawns 12 percent larger and tweens its Size back to the base while fading, and both token end and clearLook restore the base pooled Size.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round18.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 19 — clean beat before shoulder return
- Fault: the pickaxe began easing back to the shoulder on the same frame the swing ended, cutting the follow-through beat.
- Fix: adds RETURN_HOLD_SECONDS 0.04 and a clamped returnHold timer; when HG_SwingDone is true the carry waits 0.04 s before returning toward the shoulder, and any new swing or absent done flag resets the hold.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round19.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

## Round 20 — pass 2 summary proof ledger parity and scope
- Fault: pass 2 had no single feel summary, no closed proof doc or ledger rows, and no final parity and scope guard.
- Fix: adds PickaxeJuice.FEEL_PASS = 2 and feelSummary, a second carry ready print and a pass 2 feel print; closes docs/PICKAXE-AUDIT-PASS2.md with 20 rounds and the Studio Play checklist, records 20 proof ledger rows, verifies map copies byte-identical and R6 C0-only scope with no Transform or R15.
- Focused test: `scripts/test/test_pickaxe_feel_pass2_round20.py` failed first on old source, then passed after the fix.
- Proof: TEST ONLY (0 Studio Play frames).

