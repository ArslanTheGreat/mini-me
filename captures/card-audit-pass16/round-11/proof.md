# Card look pass 16 round 11 - bold stone rule between ability and stats

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the 1 px text rule between the ability and stat rows was too thin at 320 px, so the two 12 px rows blurred together
- **Fix:** a 2 px high stone Ability rule bold at 10, 120, 76 wide in 186, 176, 158 at 0.35 transparency, ZIndex 5 separates the ability row from the stat row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7815 -> 7902 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=10 PAGE_FEATURES=0 -> FACE_FEATURES=11 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round11.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. text box edge, side, rail, 12 px rows and one 8 px frame shape kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
