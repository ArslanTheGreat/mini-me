# Card look pass 15 round 01 - card face bold frame corner brackets

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the card face frame looked too thin on a 320 px phone: the 1 px corner caps did not give the frame a bold corner read.
- **Fix:** eight static 2 px Frame bracket pieces in stone 186, 176, 158 at 0.45 transparency, ZIndex 2 sit in the four card face frame corners.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (4221 -> 4885 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4006 -> 4006 bytes). Rendered pass 15 feature counts: FACE_FEATURES=0 PAGE_FEATURES=0 -> FACE_FEATURES=1 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass15_round01.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
