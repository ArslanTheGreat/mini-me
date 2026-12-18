# Card look pass 31 round 17 - Reveal chip corner bottom left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 29 stays closed and untouched.

- **Fault / gap:** The reveal chip left side rail stopped above the bottom rail, leaving the bottom left corner open.
- **Fix:** Add a static stone Reveal chip corner bottom left inside revealChip at x 6, y 1, -10, 2 x 7, stone 186,176,158 at 0.7, ZIndex 40. Fix commit `dd19b2d67`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass31_round17.py` failed first on the old source, then passed after the fix. Failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 740 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
