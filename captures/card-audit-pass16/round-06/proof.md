# Card look pass 16 round 06 - bold dark art foot band

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the art window bottom met the rarity strip with a thin floor only, so the picture had no bold base at 320 px
- **Fix:** a 4 px high dark Art foot band at 6, 85, 84 wide in INK at 0.45 transparency, ZIndex 4 sits on the bottom of the art window
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7402 -> 7487 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=5 PAGE_FEATURES=0 -> FACE_FEATURES=6 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round06.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. art, portrait, art floor, art rank line and one 8 px frame shape kept; art left alone. SVG files are synthetic mockups, not Studio Play frames.
