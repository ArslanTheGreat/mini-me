# Card look pass 24 round 20 - Reveal name width infinity guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal name width guard handled NaN and low viewport widths but not positive infinity, so an infinite camera viewport width fell through to the 26 px name size instead of the 320 px fallback 23 px size.
- **Fix:** When nameW is infinite, set nameW to 320 and set cinemaName.TextSize to 23 after the existing width-size line. Fix commit `1995840d6`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round20.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 612 tests OK (skipped=34)`; count mirror 2 OK at 7291; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
