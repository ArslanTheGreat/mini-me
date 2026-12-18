# Card look pass 36 round 08 - Art foot band end right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 35 stays closed and untouched.

- **Fault / gap:** The art foot band ended bare on the right.
- **Fix:** Add a static stone Art foot band end right at 90, 84, 1 x 6, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `71256fa4b`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass36_round08.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
