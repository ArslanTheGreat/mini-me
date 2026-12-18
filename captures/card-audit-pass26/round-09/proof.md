# Card look pass 26 round 09 - Token plate corner top left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The token plate top line started at x 3 while the left side line started at y 4, leaving the top left corner open.
- **Fix:** Add a static 1 x 1 stone Token plate corner top left inside tokenPlate at x 2, y 3, FRAME_RIM at 0.6, ZIndex 5. Fix commit `f06674132`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round09.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 642 tests OK (skipped=34)`; count mirror 2 OK at 7412; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
