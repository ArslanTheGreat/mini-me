# Card look pass 17 round 20 - bright stone heritage rule and pass 17 guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Readability fault at 320 px:** the 1 px heritage rule was dim at 0.5 transparency, so the small heritage label did not have a crisp top edge at 320 px
- **Fix:** a 0.007 high stone Heritage rule bright at 0.09, 0.933, 0.82 wide in 186, 176, 158 at 0.3 transparency, ZIndex 4 sits above the heritage line; pass 17 guard confirms parity, no banned finish, BuilderSans only, one TextScaled = true, radius 2, no gold client, all pass 16 and pass 17 tokens, cardsOn false and 20 pass 17 tests
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (12496 -> 12496 bytes) shown at actual 96 x 140 size on a 320 px-like phone and at 2x zoom. Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4444 -> 4532 bytes) at 320 px wide. Rendered pass 17 feature counts: FACE_FEATURES=8 PAGE_FEATURES=11 -> FACE_FEATURES=8 PAGE_FEATURES=12 .
- **Test:** `scripts/test/test_card_pass17_round20.py` failed first on the old source in the pass 17 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. heritage plate, rule, line, page base bar and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
