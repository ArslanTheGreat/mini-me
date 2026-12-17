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

## Close-out — pass 2 closed on the repo side (TEST ONLY)

**Status:** 20 fresh rounds from current main `61fd63c4`, each with a focused test that failed first on the old source, a real fix, a passing focused test, proof above and a `TEST ONLY` ledger row with the round commit hash. **0 Studio Play frames; 0 rounds marked done; no save and no publish.** `SAVE-LOCK.md` and Boofy's 13 read-only files were not edited; other lanes' files were not touched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Locked pickaxe contract kept: one hit per click, three-swing pattern (straight down, left diagonal, right diagonal), bare hand nothing, 30 fps, 20 frames, contact frame 7 (`7/30 s`), `PickaxeJuice.CONFIG.trail = false`, `aura = false`, `flash = false`, no trail/aura/pointlight/attachment on the tool.

**Round commits:** R1 `41e73aae`, R2 `6df809ba`, R3 `9e4287e0`, R4 `ed828721`, R5 `0c9d3515`, R6 `ab6ded10`, R7 `11b0ab31`, R8 `ee832bec`, R9 `595f850f`, R10 `fc1ba061`, R11 `7e868204`, R12 `581e0541`, R13 `4865788d`, R14 `6824b689`, R15 `c89cf21e`, R16 `ed4dc6d5`, R17 `8da99ca3`, R18 `aa118846`, R19 `a1344b6b`, R20 `d868a540`. Remote main moved to `48dc4d1f` (card pass 2, world audit pass 1, guardian sweeps) during close-out; merge `49d3b679` kept both sides, then the close-out commit landed on top. Remote main kept moving before push (`2da5ba50` card pass 2 rounds 7-15 and NPC pass 1 proof sync, `d1e5cf83` card pass 2 rounds 16-20, `e9754c78` NPC pass 2 rounds 01-05 and world pass 2, `69dedb4a` card pass 2 close-out and world pass 2 rounds 1-3, `latest origin/main` world pass 2 rounds 04-10, NPC pass 2 rounds 06-15 and card pass 3 rounds 01-03); each re-merge kept both sides of the board, handoff, where-we-are, README, progress feed and ledger.

**What pass 2 changed:**
- **Shoulder carry (R1-R4, R7):** idle breath (`IDLE_BREATH 0.012`, `IDLE_RATE 1.8`, `PickaxeCarry.idleLift`); walk bob and sway from planar torso travel (`WALK_SPEED 2`, `WALK_BOB 0.035`, `WALK_SWAY 0.028`, `WALK_RATE 9.5`, `MOTION_BLEND 0.14`, `motionNow`); sprint faster bob, back lean and lowered head (`SPRINT_SPEED 18`, `SPRINT_BOB 0.055`, `SPRINT_RATE 13.0`, `SPRINT_LEAN 0.06`, `SPRINT_HEAD -0.055`); jump tuck in `Jumping`/`Freefall` or fast rise (`AIR_TUCK 0.10`, `AIR_HEAD 0.08`, `AIR_BLEND 0.16`); all carry offsets scaled by blend weight so the pose fades without a pop while swinging; `HG_PickCarryMotion` and `HG_PickCarryPace` published and cleared on cleanup.
- **Off-shoulder, return and rhythm (R5, R6, R8, R19):** `OFF_BLEND_SECONDS 0.12` takes the pickaxe off the shoulder in about 0.12 s at 60 fps, before contact frame 7; `RETURN_BLEND_SECONDS 0.24` softens the return to the shoulder and reaches carry weight 1 cleanly; `RHYTHM_RELEASE { 1.0, 1.08, 1.16 }` and `rhythmFor(stage)` make stages 2 and 3 leave the shoulder slightly faster, with `HG_PickCarryStage` published; `RETURN_HOLD_SECONDS 0.04` adds a short beat after `HG_SwingDone` before easing back to the shoulder.
- **Three-swing stage feel (R9):** `PickaxeJuice.STAGE_FEEL` with down/left/right rows and `PickaxeJuice.stageFeel(stage)` finite clamp for slash shape, spark bias, impact scale and bar width.
- **Slash (R10-R12, R18):** per-stage span, radius, length, thickness and `extraTilt`; tapered thickness (`slashTaper 0.55`), warm hot core (`slashHotMix 0.45`, `finiteNumber`), staggered per-segment fades (`slashStagger 0.012`) with dimmer tail (`slashTailAlpha 0.38`), and a pop scale from `slashScaleFrom 1.12` that tweens back and restores the pooled base `Size` at token end and `clearLook`.
- **Impact frame (R13, R14):** stage-scaled brightness, contrast, saturation and warmed colour; pooled `HG_ImpactFrameBar` accent line scaled by stage bar width, shown under `Juice.on` and hidden/restored on timer end and `clearLook`.
- **Sparks (R15-R17):** stage bias/fan (`HG_ImpactStage`/`HG_ComboStage`, `sparkBias`, `sparkUp`), hot start blended by index toward warm white and tweened back to the tier glow (`sparkHotMix 0.55`), flight spin (`sparkSpinDeg 95`), three-way wave offsets (`sparkWave 0.10`) and deterministic size variation (`sparkSizeJitter 0.35`, about 0.825-1.175).
- **Summary (R20):** `PickaxeJuice.FEEL_PASS = 2` and `feelSummary`, carry and juice pass 2 ready prints, doc/ledger/parity/scope test, map copies byte-identical for `PickaxeCarry`, `PickaxeJuice` and `PickaxeJuiceClient`.

**Checks:** all 20 focused pass 2 tests failed first and passed after their fixes; `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py'` -> `Ran 603 tests`, `OK (skipped=223)`; `python3 scripts/proof_ledger.py --check` clean (0 PLAY FRAME, 4 PC ONLY, 1160 TEST ONLY); `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/baseline.py verify` -> `BASELINE OK`; map copies byte-identical. Full suite on the first merged tree (`48dc4d1f`): `Ran 3959 tests in 70.460s`, `FAILED (failures=2, errors=13, skipped=1787)`; both failures were stale `test_count_mirror` entries fixed by syncing to 3959 tests and the 13 errors were outside this lane in `test_npc_pass1_round01..20` (no Luau binary in `.tools` on this VM). Full suite on the final merged tree (`2da5ba50`): `Ran 3969 tests in 75.883s`, `FAILED (failures=3, skipped=1800)` before the mirror sync; all 3 were stale count-mirror pins (`test_count_mirror` feed and README, plus historical `test_pickaxe_pass335` round 18 which checks the README count appears in feed checks), fixed by syncing README and progress.json to **3969 tests**; no card, NPC, pickaxe or parity failure remained. Remote main then moved to `d1e5cf83` (card pass 2 rounds 16-20); the last merged tree ran `Ran 3975 tests in 78.841s`, `FAILED (failures=2, skipped=1800)` with only stale `test_count_mirror` feed and README lines, fixed by syncing README and progress.json to **3975 tests**; after the mirror sync the full suite passed. Remote main then moved to `e9754c78` (NPC pass 2 rounds 01-05, world pass 2); that merged tree ran `Ran 3982 tests in 73.857s`, `FAILED (failures=3, skipped=1805)` with only stale count-mirror pins (`test_count_mirror` x2 and `test_pickaxe_pass335` round 18 README/feed mirror), fixed by syncing README and progress.json to **3982 tests**; after the mirror sync the full suite passes. Remote main then moved through `69dedb4a` and `latest origin/main` (card pass 2 close-out, world pass 2 rounds 1-7, NPC pass 2 rounds 06-15); the final merged tree ran `Ran 4026 tests in 74.142s`, `FAILED (failures=5, skipped=1809)`; 3 were stale count-mirror pins fixed by syncing README and progress.json to **4026 tests**, and the 2 remaining failures are outside this lane (`test_map_pass9_round12` expects the old `local dust = s.dust or 0` in another lane's client after world pass 2, and `test_npc_pass1_round19` existing prompt pin after NPC pass 2); all pickaxe and count-mirror tests pass. Other lanes may push again after this close-out; the mirror is synced to 4026 at this push. Card pass 1 check: on pre-merge current main `61fd63c4` the reported card pass 1 tests failed (round03, round09, round10, round13, card_plate; plus round20 callers/parity on the merged pass 1 tree); after merging current main `48dc4d1f` (which includes card pass 2 rounds 1-6), `test_card_pass1_round03/09/10/13/20` and `test_card_plate` -> `Ran 37 tests`, `OK (skipped=18)`. No card files were touched by this lane.

**Owed Studio Play (TahaLaptop, no frames; all 20 rounds stay TEST ONLY):**
- [ ] Idle carry breath is subtle with no jitter; carry pose sits on the right shoulder; grip state returns unchanged while swinging.
- [ ] Walking adds shoulder bob/sway; sprint adds faster bob, back lean and lowered head; jump tucks the handle and head and eases back on landing; check `HG_PickCarryMotion` and `HG_PickCarryPace`.
- [ ] Off-shoulder release clears before contact frame 7 (about 0.12 s); return half waits 0.04 s after `HG_SwingDone` then eases back over about 0.24 s and reaches full carry without hovering short of the shoulder.
- [ ] Three-swing rhythm: straight down `1.0`, left diagonal `1.08`, right diagonal `1.16`; check `HG_PickCarryStage` and that the pickaxe is clean on the shoulder again after each swing.
- [ ] Stage feel rows: left diagonal slants left with a left-biased spark fan, right diagonal slants right with wider/brighter slash, right-biased sparks, stronger impact frame and wider accent bar.
- [ ] Slash reads as a tapered arc with a warm core, dimmer/staggered tail, quick 1.12 pop scale and clean pooled reset; sparks start hot, cool, spin, wave and vary in size; impact bar shows and clears with the frame.
- [ ] Locked contract on device: one hit per click, three-swing pattern, bare hand does nothing, 30 fps/20 frames/contact frame 7, no trail/aura/pointlight/attachment, no `Right Shoulder.Transform`, no R15; death/unequip/respawn cleanup; mobile performance; ready prints in Output.
- [ ] Save the Studio Play frames on TahaLaptop before any round is marked done. No save and no publish by this lane.
