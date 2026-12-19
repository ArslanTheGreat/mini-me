# Card look pass 17 round 04 - dark ink plate behind stat row

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the LV and BOND stat text sat on the text box with no clean dark core behind it, so the small numbers could thin at 96 x 140
- **Fix:** a dark Stat plate 74 x 11 px at 11, 122 with INK at 0.4 transparency, ZIndex 4 sits behind the stat row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (11802 -> 11992 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3612 -> 3612 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=3 PAGE_FEATURES=0 -> FACE_FEATURES=4 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass17_round04.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. stat text, dark stroke, text box, ability rule, stat underline and one 8 px frame shape kept; art untouched. SVG files are synthetic mockups, not Studio Play frames.
