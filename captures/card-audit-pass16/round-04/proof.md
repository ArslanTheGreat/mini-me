# Card look pass 16 round 04 - bold stone title foot rule

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the title bar and art window met on a hairline rule, so the title block did not separate fast from the art at 320 px
- **Fix:** a 2 px high stone Title foot at 6, 37, 84 wide in 186, 176, 158 at 0.35 transparency, ZIndex 3 closes the title block above the art
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7232 -> 7317 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=3 PAGE_FEATURES=0 -> FACE_FEATURES=4 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round04.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. title bar, name bar, art window and one 8 px frame shape kept; art untouched. SVG files are synthetic mockups, not Studio Play frames.
