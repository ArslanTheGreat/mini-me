# Card look pass 34 round 02 - Reveal mount corner top right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 33 stays closed and untouched.

- **Fault / gap:** The reveal mount top edge and right side met with an open top right corner.
- **Fix:** Add a static stone Reveal mount corner top right inside cinemaMount at x 1, -2, y 1, 1 x 1, stone 186,176,158 at 0.6, ZIndex 40. Fix commit `14d9edb81`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass34_round02.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
