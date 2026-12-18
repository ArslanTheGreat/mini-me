# Card look pass 37 round 12 - Bond band end right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 36 stays closed and untouched.

- **Fault / gap:** The bond band inside the track ended bare on the right.
- **Fix:** Add a static stone Bond band end right inside bondTrack at 0.94, 0.34, size 0.02 x 0.32, stone 186,176,158 at 0.55, ZIndex 5. Fix commit `505fd7c85`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass37_round12.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
