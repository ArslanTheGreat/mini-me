# Card look pass 17 round 08 - dark rounded back behind rank badge

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the 14 x 14 rank badge sat alone on the tier strip, so the tier letter was easy to miss at 96 x 140
- **Fix:** a rounded dark Rank badge back 18 x 18 px at 70, 89 with TITLE_BAR_INK at 0.3 transparency, ZIndex 3, radius 3 sits behind the rank badge
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12334 -> 12496 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3612 -> 3612 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=7 PAGE_FEATURES=0 -> FACE_FEATURES=8 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass17_round08.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. rank badge, rank text, badge edge, tier strip and one 8 px frame shape kept; art untouched. SVG files are synthetic mockups, not Studio Play frames.
