# Pickaxe feel pass 6 audit (TEST ONLY)

- Pass 6 is TEST ONLY: 0 Studio Play frames; Studio Play checklist owed on TahaLaptop.
- Locked contract: one hit per click, three-swing pattern (down/left/right), bare hand nothing, 30 fps, 20 frames, contact frame 7 (7/30 s), trail/aura/flash false, no trail/aura/pointlight/attachment on the tool. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
- Scope: SAVE-LOCK.md and Boofy read-only files untouched; NPC, world/HUD/map and floating card lanes untouched; no save, no publish. The 4 outside-lane world/map failures were not touched.

## Round 01: Run-to-walk settle

- Fault: Dropping from sprint to walk ended the fast bob with no settle beat, so the shoulder carry popped.
- Fix: Add SETTLE_DIP 0.016 and SETTLE_BLEND 0.14, detect a run target drop while walking in motionNow into decaying st.runSettle, add the settle dip, expose settle in the pose and HG_PickCarrySettle, and reset the field in attach.
- Test: `scripts/test/test_pickaxe_feel_pass6_round01.py` failed first then passed.
- Proof: TEST ONLY, 0 Studio Play frames.
