# Card look pass 33 round 06 - Description accent cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 32 stays closed and untouched.

- **Fault / gap:** The description accent rule on the page ended bare on the right with no cap.
- **Fix:** Add a static stone Description accent cap right at 0.937, 0.336, size 0.006 x 0.016, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `b9ab42194`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass33_round06.py` failed first on the old source, then passed after the fix. Failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, mine, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone 186,176,158 and ink 23,19,16; one `TextScaled = true` in CardArt; companion hides with B.
