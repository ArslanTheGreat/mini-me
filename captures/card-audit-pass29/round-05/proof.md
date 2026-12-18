# Card look pass 29 round 05 - Detail title plate corner top left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Detail title plate rails met without a corner token, so the top left corner read open.
- **Fix:** Add a static Detail title plate corner top left inside detailTitlePlate at offset 6, 2, 1 x 1, stone at 0.7, ZIndex 39. Fix commit `4e701fe04`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass29_round05.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; mine off limits untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
