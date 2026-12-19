# Card look pass 15 round 13 - page bond track bright lip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the page bond bar read as a plain thin track and fill with no shine, so the progress row looked flat at 320 px
- **Fix:** the bond track now gets a quiet bright lip line across the top of the bar for a richer progress row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6137 -> 6137 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4338 -> 4422 bytes). Rendered pass 15 feature counts: FACE_FEATURES=9 PAGE_FEATURES=4 -> FACE_FEATURES=9 PAGE_FEATURES=5 .
- **Test:** `scripts/test/test_card_pass15_round13.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
