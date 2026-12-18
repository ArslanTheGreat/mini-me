# Card look pass 25 round 05 - Description foot corner left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The description box side line stopped at y 0.88 while the foot band started at y 0.94, leaving the bottom left corner open.
- **Fix:** Add a static Description foot corner left inside sentenceBox at scale 0.04, 0.88, size 0.015 x 0.06, FRAME_RIM at 0.55, ZIndex 2. Fix commit `1db2589c0`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round05.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 617 tests OK (skipped=34)`; count mirror 2 OK at 7337; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
