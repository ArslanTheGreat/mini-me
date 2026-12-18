# Card look pass 16 round 13 - bold stone base bar on card frame

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the card bottom edge was two 1 px lines, so the bold frame sides ended softly at the bottom at 320 px
- **Fix:** a 2 px high stone Frame base bar at 6, 136, 84 wide in 186, 176, 158 at 0.3 transparency, ZIndex 3 closes the card frame bottom
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7989 -> 8075 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=12 PAGE_FEATURES=0 -> FACE_FEATURES=13 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round13.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. frame bracket, rails, base rules, one 8 px frame shape and art kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
