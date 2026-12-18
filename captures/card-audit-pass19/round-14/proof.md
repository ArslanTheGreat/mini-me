# Card look pass 19 round 14 - Detail bad row cleanup

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** openDetail returned early on a non-table art row without clearing detailGirlId, the detail title or the open panel.
- **Fix:** Clear detailGirlId, reset the title to CARD and hide the detail panel when the resolved row is not a table.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-detail.svg](before-detail.svg) -> [after-detail.svg](after-detail.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round14.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
