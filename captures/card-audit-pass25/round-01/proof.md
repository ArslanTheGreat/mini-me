# Card look pass 25 round 01 - Name plate base corner left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The name plate side lines stopped at y 33 while the base line sat at y 34, leaving a one pixel gap at the bottom left corner.
- **Fix:** Add a static 1 x 1 stone Name plate base corner left at x 10, y 33, FRAME_RIM at 0.65, ZIndex 4. Fix commit `b24c8c483`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round01.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 613 tests OK (skipped=34)`; count mirror 2 OK at 7333; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
