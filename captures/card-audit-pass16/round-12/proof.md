# Card look pass 16 round 12 - bold rank colour stat underline

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the LV and BOND stat row had no bold closing line, so the stats read as loose text at the bottom of the text box
- **Fix:** a 2 px high rank.colour Stat underline at 10, 132, 76 wide at 0.4 transparency, ZIndex 4 sits under the stat row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7902 -> 7989 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=11 PAGE_FEATURES=0 -> FACE_FEATURES=12 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round12.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. stat text, dark stroke, ability rule, text rule and one 8 px frame shape kept; subtle rarity cue only. SVG files are synthetic mockups, not Studio Play frames.
