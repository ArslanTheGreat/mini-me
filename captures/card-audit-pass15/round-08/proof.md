# Card look pass 15 round 08 - card face text box side rail

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Player look fault:** the text box left edge was a single thin line, so the ability and stat rows looked loose beside the bold new frame
- **Fix:** the text box now gets a 2 px stone rail that anchors the ability and stat rows at 320 px
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face: [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6054 -> 6137 bytes). Description page: [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4006 -> 4006 bytes). Rendered pass 15 feature counts: FACE_FEATURES=8 PAGE_FEATURES=0 -> FACE_FEATURES=9 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass15_round08.py` failed first on the old source in the pass 15 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt. SVG files are synthetic mockups, not Studio Play frames.
