# Card look pass 17 round 16 - deeper dark stroke on pill ability name

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the 12 px ability name had a 0.5 transparency stroke, so it could thin against the pill lead block at 320 px
- **Fix:** pillText.TextStrokeTransparency = 0.3 deepens the dark stroke on the ability pill name
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12496 -> 12496 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4216 -> 4273 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=8 PAGE_FEATURES=7 -> FACE_FEATURES=8 PAGE_FEATURES=8 .
- **Test:** `scripts/test/test_card_pass17_round16.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. pill core, lead block, edge tick, 12 px size and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
