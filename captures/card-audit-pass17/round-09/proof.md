# Card look pass 17 round 09 - dark core plate behind page title

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the 16 px page title sat on a mid-tone title bar, so the name did not read as fast as the card name at 320 px
- **Fix:** a dark Page title core 0.82 by 0.10 at 0.09, 0.05 with INK at 0.3 transparency, ZIndex 2 sits behind the page title
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12496 -> 12496 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3612 -> 3707 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=8 PAGE_FEATURES=0 -> FACE_FEATURES=8 PAGE_FEATURES=1 .
- **Test:** `scripts/test/test_card_pass17_round09.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. page title bar, title strap, band, lip, 16 px size and one TextScaled = true helper kept; art untouched. SVG files are synthetic mockups, not Studio Play frames.
