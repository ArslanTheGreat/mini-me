# Card look pass 16 round 16 - bold rank colour lead block in ability pill

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the ability pill had a 2 px stone tick only, so the 12 px ability name did not stand out fast at 320 px
- **Fix:** a 0.018 wide, 0.07 tall rank.colour Page pill lead at 0.07, 0.22 at 0.35 transparency, ZIndex 4 sits inside the left edge of the pill
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (8075 -> 8075 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4038 -> 4124 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=13 PAGE_FEATURES=2 -> FACE_FEATURES=13 PAGE_FEATURES=3 .
- **Test:** `scripts/test/test_card_pass16_round16.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. pill tint, rarity edge, pill text, 12 px size and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
