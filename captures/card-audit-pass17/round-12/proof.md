# Card look pass 17 round 12 - dark core plate behind page facts

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the gem, trade and tier facts row sat on a shallow strip with thin edges, so it did not read fast at 320 px
- **Fix:** a dark Facts plate 0.84 by 0.10 at 0.08, 0.755 with INK at 0.4 transparency, ZIndex 4 sits behind the facts row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12496 -> 12496 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3892 -> 3981 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=8 PAGE_FEATURES=3 -> FACE_FEATURES=8 PAGE_FEATURES=4 .
- **Test:** `scripts/test/test_card_pass17_round12.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. page stat strip, facts rule, lip, right line, 12 px facts and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
