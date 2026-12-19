# Card look pass 17 round 15 - dark stroke on page title

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the 16 px page heading was plain PAPER text with no dark stroke, so thin letter edges could soften on the title bar
- **Fix:** heading.TextStrokeColor3 = TITLE_BAR_INK with heading.TextStrokeTransparency = 0.45 adds a dark stroke to the page title
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12496 -> 12496 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4159 -> 4216 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=8 PAGE_FEATURES=6 -> FACE_FEATURES=8 PAGE_FEATURES=7 .
- **Test:** `scripts/test/test_card_pass17_round15.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. page title core, title strap, band, lip, 16 px size and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
