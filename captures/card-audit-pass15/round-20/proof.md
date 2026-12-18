# Card look pass 15 round 20 - page stat strip right side line and pass 15 guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the page stat strip right edge was open between the top and foot rules, so the tier row looked unfinished at 320 px
- **Fix:** the stat strip now closes with a dark inner side line, finishing the page frame and guarding all of pass 15
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6388 -> 6388 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4671 -> 4755 bytes). Rendered pass 15 feature counts: FACE_FEATURES=12 PAGE_FEATURES=8 -> FACE_FEATURES=12 PAGE_FEATURES=9 .
- **Test:** `scripts/test/test_card_pass15_round20.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
