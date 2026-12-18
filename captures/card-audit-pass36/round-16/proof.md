# Card look pass 36 round 16 - Tier ink plate rail foot right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 35 stays closed and untouched.

- **Fault / gap:** The tier ink plate right rail stopped short of the plate base with no foot.
- **Fix:** Add a static stone Tier ink plate rail foot right inside tierInkPlate at 0.96, 0.85, size 0.02 x 0.04, stone 186,176,158 at 0.65, ZIndex 6. Fix commit `71256fa4b`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass36_round16.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
