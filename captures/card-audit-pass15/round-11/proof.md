# Card look pass 15 round 11 - page ability pill bright side tick

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the page ability pill read as a soft cloth chip with no bright inner detail, so it looked flat at 320 px
- **Fix:** the ability pill now gets a bright stone side tick that frames the 12 px ability name
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6137 -> 6137 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4172 -> 4254 bytes). Rendered pass 15 feature counts: FACE_FEATURES=9 PAGE_FEATURES=2 -> FACE_FEATURES=9 PAGE_FEATURES=3 .
- **Test:** `scripts/test/test_card_pass15_round11.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
