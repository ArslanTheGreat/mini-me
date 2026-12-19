# Card look pass 15 round 18 - page title rarity accent tick

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the page title row had bright lips but no rarity link, so it read plain beside the card face title accent
- **Fix:** the page name now gets a quiet rank colour tick beside it, tying the title to the tier
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6388 -> 6388 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4505 -> 4587 bytes). Rendered pass 15 feature counts: FACE_FEATURES=12 PAGE_FEATURES=6 -> FACE_FEATURES=12 PAGE_FEATURES=7 .
- **Test:** `scripts/test/test_card_pass15_round18.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
