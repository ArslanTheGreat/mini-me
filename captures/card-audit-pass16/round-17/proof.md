# Card look pass 16 round 17 - bold rank colour strap on description box

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the description box had thin side lines only, so the ability sentence panel did not read as a strong block at 320 px
- **Fix:** a 0.03 wide rank.colour Description strap at 0.06, 0.34, 0.38 tall at 0.4 transparency, ZIndex 4 runs down the left of the description box beside the text
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (8075 -> 8075 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4124 -> 4213 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=13 PAGE_FEATURES=3 -> FACE_FEATURES=13 PAGE_FEATURES=4 .
- **Test:** `scripts/test/test_card_pass16_round17.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. description box, side and right lines, accent, 12 px sentence and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
