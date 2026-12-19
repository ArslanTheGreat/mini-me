# Card look pass 15 round 04 - card face rank band bright lip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the rank band was a 3 px colour strip with a dark rule only, so the rarity edge looked thin and dull at 320 px
- **Fix:** the rank band now gets a bright stone lip on its right edge that lifts the dark rule and makes the rarity edge read bolder
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (5135 -> 5218 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4006 -> 4006 bytes). Rendered pass 15 feature counts: FACE_FEATURES=4 PAGE_FEATURES=0 -> FACE_FEATURES=5 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass15_round04.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
