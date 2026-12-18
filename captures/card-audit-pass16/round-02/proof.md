# Card look pass 16 round 02 - bold stone title edge tab

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the title row had a dark plate but no strong left edge, so the name did not lock to the frame edge at 320 px
- **Fix:** a 3 px wide stone Title edge tab at 7, 9, 26 tall in 186, 176, 158 at 0.25 transparency, ZIndex 3 stands at the left of the title
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7063 -> 7147 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=1 PAGE_FEATURES=0 -> FACE_FEATURES=2 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round02.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. name plate, title bar, name size and one 8 px frame shape kept; art untouched. SVG files are synthetic mockups, not Studio Play frames.
