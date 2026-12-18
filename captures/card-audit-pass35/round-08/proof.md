# Card look pass 35 round 08 - Frame base bar cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 34 stays closed and untouched.

- **Fault / gap:** The frame base bar ended bare on the right.
- **Fix:** Add a static stone Frame base bar cap right at 90, 135, 1 x 4, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `6affd275b`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass35_round08.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
