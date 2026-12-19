# Card look pass 16 round 15 - bold rank colour band under page title

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the page title row ended on a 1 px lip, so the 16 px name block did not separate fast from the ability pill row at 320 px
- **Fix:** a 0.014 high rank.colour Page title band at 0.06, 0.152, 0.88 wide at 0.45 transparency, ZIndex 3 runs under the page title row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (8075 -> 8075 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3951 -> 4038 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=13 PAGE_FEATURES=1 -> FACE_FEATURES=13 PAGE_FEATURES=2 .
- **Test:** `scripts/test/test_card_pass16_round15.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. page title bar, title strap, title lip, divider and one TextScaled = true helper kept; subtle rarity cue only. SVG files are synthetic mockups, not Studio Play frames.
