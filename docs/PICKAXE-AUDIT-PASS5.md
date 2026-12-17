# Pickaxe feel pass 5 audit (TEST ONLY)

- Pass 5 is TEST ONLY: 0 Studio Play frames; Studio Play checklist owed on TahaLaptop.
- Locked contract: one hit per click, three-swing pattern (down/left/right), bare hand nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), trail/aura/flash false, no trail/aura/pointlight/attachment on the tool. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
- Scope: SAVE-LOCK.md and Boofy read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save, no publish.

## Round 01: Motion shift dip

- Fault: Idle, walk and sprint transitions changed the carry pose with no transition beat, so the shoulder still snapped between motion states.
- Fix: Add SHIFT_DIP 0.018 and SHIFT_BLEND 0.09, detect walk/sprint target changes in motionNow into a decaying st.shift, fold shift * shiftDip * carryWeight into dip, expose shift in the pose and HG_PickCarryShift, and reset the fields in attach.
- Test: `scripts/test/test_pickaxe_feel_pass5_round01.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.
