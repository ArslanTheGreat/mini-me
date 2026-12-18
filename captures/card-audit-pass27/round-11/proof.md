# Card look pass 27 round 11 - Page stat corner bottom left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page stat strip left side stopped at y 0.76 while the lip and foot sat lower, leaving the bottom left corner open.
- **Fix:** Add a static Page stat corner bottom left inside statStrip at scale 0.04, 0.76, size 0.015 x 0.10, FRAME_RIM at 0.6, ZIndex 2. Fix commit `6be57be06`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass27_round11.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 665 tests OK (skipped=34)`; count mirror 2 OK at 7470; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
