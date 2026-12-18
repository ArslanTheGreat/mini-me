# Card look pass 32 round 12 - Detail top band cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 31 stays closed and untouched.

- **Fault / gap:** The detail top band ended bare on the right with no end cap.
- **Fix:** Add a static stone Detail top band cap right inside detailTopBand at x 1, -1, y -1, 1 x 4, stone 186,176,158 at 0.55, ZIndex 39. Fix commit `87f11b22a`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass32_round12.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
