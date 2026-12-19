# Card look pass 33 round 08 - Edge mount rail cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 32 stays closed and untouched.

- **Fault / gap:** The outgoing edge card mount top rail ended bare on the right.
- **Fix:** Add a static stone Edge mount rail cap right inside edgeMount at x 1, -10, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 1. Fix commit `b9ab42194`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass33_round08.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
