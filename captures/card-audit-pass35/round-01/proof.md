# Card look pass 35 round 01 - Text box right cap top

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 34 stays closed and untouched.

- **Fault / gap:** The text box right rail started below its top corner with an open 2 x 2 cap gap.
- **Fix:** Add a static stone Text box right cap top at 88, 108, 2 x 2, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `6affd275b`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass35_round01.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
