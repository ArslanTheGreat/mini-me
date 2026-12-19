# Card look pass 16 round 09 - bold rarity strap across tier strip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the rarity cue on the tier strip was a 1 px shine, so at 320 px the tier band still read weak
- **Fix:** a 3 px high rank.colour Rarity strap at 6, 91, 84 wide at 0.55 transparency, ZIndex 3 runs across the top of the tier strip
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7643 -> 7728 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=8 PAGE_FEATURES=0 -> FACE_FEATURES=9 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round09.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. tier plate, word, rank badge, shine and subtle rarity cue kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
