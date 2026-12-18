# Card look pass 27 round 20 - Chip control fallback guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** When a chip name was whitespace-only and the id was control-only, the id passed the visible check before control cleanup, so the final cleaned chip text left no visible name.
- **Fix:** After the chip control cleanup, read the chip text with controls removed and reset it to the ? name when only the separator remains before the viewport width is read. Fix commit `803e0627c`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass27_round20.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 675 tests OK (skipped=34)`; count mirror 2 OK at 7480; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
