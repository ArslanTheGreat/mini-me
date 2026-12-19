# Card look pass 15 round 09 - page title bar inner lip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the standalone description page title bar had one dark highlight and read flatter than the new card face title bar
- **Fix:** the page title bar now gets a bright stone inner lip that lifts the name row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6137 -> 6137 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4006 -> 4089 bytes). Rendered pass 15 feature counts: FACE_FEATURES=9 PAGE_FEATURES=0 -> FACE_FEATURES=9 PAGE_FEATURES=1 .
- **Test:** `scripts/test/test_card_pass15_round09.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
