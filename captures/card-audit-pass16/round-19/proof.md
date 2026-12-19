# Card look pass 16 round 19 - bold stone band across bond track

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the bond bar read as a thin track with a 1 px lip only, so the progress row got lost at the page bottom at 320 px
- **Fix:** a stone Bond band at 0.04, 0.34, 0.92 by 0.32 inside the bond track in 186, 176, 158 at 0.55 transparency, ZIndex 4 runs across the middle of the bar
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (8075 -> 8075 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4301 -> 4389 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=13 PAGE_FEATURES=5 -> FACE_FEATURES=13 PAGE_FEATURES=6 .
- **Test:** `scripts/test/test_card_pass16_round19.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. bond track, fill, lip, line and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
