# Card look pass 15 round 16 - card face art floor rarity line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the art window floor was a plain dark base, so the rarity cue did not touch the picture edge at 320 px
- **Fix:** the art window floor now gets a quiet rank colour line that ties the picture window to the tier
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6221 -> 6305 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4505 -> 4505 bytes). Rendered pass 15 feature counts: FACE_FEATURES=10 PAGE_FEATURES=6 -> FACE_FEATURES=11 PAGE_FEATURES=6 .
- **Test:** `scripts/test/test_card_pass15_round16.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
