# Card look pass 27 round 12 - Page stat corner bottom right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page stat strip right side stopped at y 0.76 while the lip and foot sat lower, leaving the bottom right corner open.
- **Fix:** Add a static Page stat corner bottom right inside statStrip at scale 0.965, 0.76, size 0.015 x 0.10, FRAME_RIM at 0.7, ZIndex 2. Fix commit `60a20a03f`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass27_round12.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 666 tests OK (skipped=34)`; count mirror 2 OK at 7471; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
