# Card look pass 15 round 17 - card face top frame bright lip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the bold top frame edge between the new brackets was still one flat tone, so the frame top looked unfinished at 320 px
- **Fix:** the top frame edge now gets a bright stone lip that closes the bolder frame into a layered stone border
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6305 -> 6388 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4505 -> 4505 bytes). Rendered pass 15 feature counts: FACE_FEATURES=11 PAGE_FEATURES=6 -> FACE_FEATURES=12 PAGE_FEATURES=6 .
- **Test:** `scripts/test/test_card_pass15_round17.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
