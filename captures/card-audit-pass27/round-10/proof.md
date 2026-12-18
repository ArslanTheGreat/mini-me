# Card look pass 27 round 10 - Page rank corner bottom right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page rank badge right side ended at y 0.80 while the foot rail sat at y 0.80 to 0.92, leaving the bottom right corner open.
- **Fix:** Add a static Page rank corner bottom right inside pageRank at scale 0.92, 0.80, size 0.04 x 0.12, FRAME_RIM at 0.6, ZIndex 6. Fix commit `0bb19f9f4`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass27_round10.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 664 tests OK (skipped=34)`; count mirror 2 OK at 7469; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
