# Card look pass 17 round 07 - deeper dark stroke on card stats

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the LV and BOND stat stroke was light at 0.55 transparency, so small numbers could thin at 96 x 140
- **Fix:** statLabel.TextStrokeTransparency = 0.25 deepens the dark stroke on the stat row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12220 -> 12334 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3612 -> 3612 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=6 PAGE_FEATURES=0 -> FACE_FEATURES=7 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass17_round07.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. stat size, stat plate, ability rule, stat underline and one 8 px frame shape kept; art untouched. SVG files are synthetic mockups, not Studio Play frames.
