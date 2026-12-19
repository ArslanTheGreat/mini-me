# Card look pass 16 round 18 - bold stone rule above page stat strip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the stat strip met the description box on a thin edge, so the gem, trade and tier row did not separate fast at 320 px
- **Fix:** a 0.012 high stone Page facts rule at 0.06, 0.748, 0.88 wide in 186, 176, 158 at 0.35 transparency, ZIndex 3 sits between the description box and the stat strip
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (8075 -> 8075 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4213 -> 4301 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=13 PAGE_FEATURES=4 -> FACE_FEATURES=13 PAGE_FEATURES=5 .
- **Test:** `scripts/test/test_card_pass16_round18.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. stat strip edge, lip, right line, facts stroke and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
