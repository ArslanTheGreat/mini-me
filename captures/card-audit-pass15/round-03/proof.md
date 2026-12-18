# Card look pass 15 round 03 - card face title bar inner lip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the card face title bar had one dark highlight and read flat at 320 px, so the name row lacked a bright bevel edge
- **Fix:** the title bar now gets a bright stone inner lip under its top edge for a richer two-tone bevel
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (5052 -> 5135 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4006 -> 4006 bytes). Rendered pass 15 feature counts: FACE_FEATURES=3 PAGE_FEATURES=0 -> FACE_FEATURES=4 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass15_round03.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
