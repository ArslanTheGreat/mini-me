# Card look pass 15 round 10 - page rank band bright edge

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the standalone description page rank band was a plain colour strip with no bright edge, so it read thinner than the card face rank band
- **Fix:** the page rank band now gets a bright stone edge line that makes the rarity edge read bolder at 320 px
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6137 -> 6137 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4089 -> 4172 bytes). Rendered pass 15 feature counts: FACE_FEATURES=9 PAGE_FEATURES=1 -> FACE_FEATURES=9 PAGE_FEATURES=2 .
- **Test:** `scripts/test/test_card_pass15_round10.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
