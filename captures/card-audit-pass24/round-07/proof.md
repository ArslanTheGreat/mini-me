# Card look pass 24 round 07 - Page stat corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page stat strip had no corner piece between the top edge at 0.18 and the right rail at 0.24, so the right corner read open.
- **Fix:** Add a static Page stat corner right inside statStrip at scale 0.965, 0.18, size 0.015 x 0.06, FRAME_RIM at 0.7, ZIndex 2. Fix commit `325538d3c`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round07.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 598 tests OK (skipped=34)`; count mirror 2 OK at 7277; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
