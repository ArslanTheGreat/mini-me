# Card look pass 27 round 09 - Page rank corner bottom left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page rank badge left side ended at y 0.80 while the foot rail sat at y 0.80 to 0.92, leaving the bottom left corner open.
- **Fix:** Add a static Page rank corner bottom left inside pageRank at scale 0.04, 0.80, size 0.04 x 0.12, FRAME_RIM at 0.6, ZIndex 6. Fix commit `4b2f49269`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass27_round09.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 663 tests OK (skipped=34)`; count mirror 2 OK at 7468; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
