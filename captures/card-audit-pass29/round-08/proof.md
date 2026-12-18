# Card look pass 29 round 08 - Binder band cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 28 stays closed and untouched.

- **Fault / gap:** The binder band under the collection title started bare on the right with no end cap.
- **Fix:** Add a static stone Binder band cap right inside binderBand at the right end, 2 x 4, stone 186,176,158 at 0.55, ZIndex 31. Fix commit `d1970476f`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass29_round08.py` failed first on the old source, then passed after the fix. Focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; neutral stone 186,176,158 and ink 23,19,16; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hides with B.
