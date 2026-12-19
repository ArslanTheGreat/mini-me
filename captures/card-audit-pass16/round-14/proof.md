# Card look pass 16 round 14 - bold rank colour page title strap

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the page title had a 1 px accent tick only, so the 16 px name did not anchor fast at the left edge at 320 px
- **Fix:** a 0.02 wide rank.colour Page title strap at 0.06, 0.05, 0.11 tall at 0.3 transparency, ZIndex 4 stands beside the page name
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (8075 -> 8075 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3951 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=13 PAGE_FEATURES=0 -> FACE_FEATURES=13 PAGE_FEATURES=1 .
- **Test:** `scripts/test/test_card_pass16_round14.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. page title bar, name size, title lip, title accent and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
