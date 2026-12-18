# Card look pass 16 round 07 - larger dark token backing medallion

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the 10 px tier shape token sat on a 14 px medallion that got lost in bright cloth art at 320 px
- **Fix:** an 18 x 18 px round dark Token backing at 74, 35 with INK at 0.2 transparency, ZIndex 2 sits behind the token plate
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7487 -> 7549 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=6 PAGE_FEATURES=0 -> FACE_FEATURES=7 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round07.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. token plate, shape token, medallion ring and one 8 px frame shape kept; art left alone. SVG files are synthetic mockups, not Studio Play frames.
