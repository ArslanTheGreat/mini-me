# Card look pass 25 round 20 - Chip viewport width infinity guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal chip width guard handled NaN and low viewport widths but not positive infinity, so an infinite camera width fell through the 390 px height test and picked the 42 px chip height instead of the narrow fallback.
- **Fix:** After chipW is clamped, if chipViewW is infinite set it to the 320 px fallback before the chip height expression, so the chip picks 34 px height. Fix commit `88103bc40`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round20.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 633 tests OK (skipped=34)`; count mirror 2 OK at 7353; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
