# Card look pass 16 round 05 - bold dark art header band

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the art window started right under the title rule with no bold header, so the picture merged with the title at small size
- **Fix:** a 4 px high dark Art header at 6, 40, 84 wide in INK at 0.5 transparency, ZIndex 4 sits on the top edge of the art window
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7317 -> 7402 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=4 PAGE_FEATURES=0 -> FACE_FEATURES=5 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round05.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. art, portrait, art frame corners, art brackets and one 8 px frame shape kept; art left alone. SVG files are synthetic mockups, not Studio Play frames.
