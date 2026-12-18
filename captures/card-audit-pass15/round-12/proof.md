# Card look pass 15 round 12 - page stat strip bright lower lip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the page stat strip had top and foot rules but no bright lower lip, so the tier row looked flat at 320 px
- **Fix:** the page stat strip now gets a bright stone lower lip that lifts the gem, trade and tier row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6137 -> 6137 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4254 -> 4338 bytes). Rendered pass 15 feature counts: FACE_FEATURES=9 PAGE_FEATURES=3 -> FACE_FEATURES=9 PAGE_FEATURES=4 .
- **Test:** `scripts/test/test_card_pass15_round12.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
