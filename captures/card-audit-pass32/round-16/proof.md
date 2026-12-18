# Card look pass 32 round 16 - Mount corner bottom right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 31 stays closed and untouched.

- **Fault / gap:** The binder card mount right side stopped at the bottom with an open bottom right corner.
- **Fix:** Add a static stone Mount corner bottom right inside mount at x 1, -2, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `87f11b22a`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass32_round16.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
