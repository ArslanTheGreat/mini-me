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
