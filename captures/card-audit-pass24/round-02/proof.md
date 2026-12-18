# Card look pass 24 round 02 - Name plate corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The name plate had side lines that started at y 12 below the top line at y 10, leaving a one pixel gap at the top right corner.
- **Fix:** Add a static 1 x 1 stone Name plate corner right at x 85, y 11, FRAME_RIM at 0.65, ZIndex 4. Fix commit `dcd5ff1df`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round02.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 593 tests OK (skipped=34)`; count mirror 2 OK at 7272; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
