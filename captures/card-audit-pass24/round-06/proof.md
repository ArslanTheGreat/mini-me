# Card look pass 24 round 06 - Page stat corner left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page stat strip had a top edge and side rails but no corner piece between the top edge at 0.18 and the side rail at 0.24, so the left corner read open.
- **Fix:** Add a static Page stat corner left inside statStrip at scale 0.04, 0.18, size 0.015 x 0.06, FRAME_RIM at 0.6, ZIndex 2. Fix commit `3f9004bb5`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round06.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 597 tests OK (skipped=34)`; count mirror 2 OK at 7276; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
