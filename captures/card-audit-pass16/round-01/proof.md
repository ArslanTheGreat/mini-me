# Card look pass 16 round 01 - bold name plate behind card title

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the card face title sat on the title bar gradient alone, so the name did not stand out fast at small size
- **Fix:** a broad dark Name plate 80 x 27 px at 8, 9 with INK at 0.3 transparency, ZIndex 2 sits behind the title text
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (6971 -> 7063 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=0 PAGE_FEATURES=0 -> FACE_FEATURES=1 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round01.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. title bar, name size, title rule and one 8 px frame shape kept; art untouched. SVG files are synthetic mockups, not Studio Play frames.
