# Card look pass 17 round 11 - dark core plate behind description text

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the 12 px description sentence sat on a plain dark box with a weak edge, so long lines tired the eye at 320 px
- **Fix:** a dark Sentence plate 0.82 by 0.36 at 0.09, 0.35 with INK at 0.35 transparency, ZIndex 2 sits behind the description text
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12496 -> 12496 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3802 -> 3892 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=8 PAGE_FEATURES=2 -> FACE_FEATURES=8 PAGE_FEATURES=3 .
- **Test:** `scripts/test/test_card_pass17_round11.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. description box, strap, accent, side and right lines, 12 px text and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
