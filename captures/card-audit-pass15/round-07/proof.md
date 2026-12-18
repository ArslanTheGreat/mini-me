# Card look pass 15 round 07 - art window bold corner brackets

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the art window corners were 1 px thin lines, so the picture frame looked weak at 320 px next to the new bold card frame
- **Fix:** the art window now gets bold 2 px stone corner brackets that frame the picture clearly at 320 px
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (5386 -> 6054 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4006 -> 4006 bytes). Rendered pass 15 feature counts: FACE_FEATURES=7 PAGE_FEATURES=0 -> FACE_FEATURES=8 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass15_round07.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
