# Card look pass 31 round 14 - Mount corner top right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 29 stays closed and untouched.

- **Fault / gap:** The binder card mount top rail and right side met with an open top right corner.
- **Fix:** Add a static stone Mount corner top right inside mount at x 1, -2, y 1, 1 x 1, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `dd19b2d67`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass31_round14.py` failed first on the old source, then passed after the fix. Failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
