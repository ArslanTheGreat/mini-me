# Card look pass 15 round 02 - card face frame side rails

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** even with bold corners the card face frame sides were still a hairline at 320 px, so the card still looked thin
- **Fix:** the card face frame now gets 2 px stone side rails that join the corner brackets into a bold layered frame
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (4885 -> 5052 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4006 -> 4006 bytes). Rendered pass 15 feature counts: FACE_FEATURES=1 PAGE_FEATURES=0 -> FACE_FEATURES=3 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass15_round02.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
