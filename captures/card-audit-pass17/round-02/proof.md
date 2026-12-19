# Card look pass 17 round 02 - dark ink core behind tier word

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the tier word sat on a dark plate with a busy rank band edge, so the word did not read fast at small size
- **Fix:** a dark Tier ink plate 56 x 10 px at 11, 93 with INK at 0.3 transparency, ZIndex 5 sits directly behind the tier word
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (11424 -> 11612 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3612 -> 3612 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=1 PAGE_FEATURES=0 -> FACE_FEATURES=2 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass17_round02.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. tier plate, rarity strap, tier underline, rank badge and subtle rarity cue kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
