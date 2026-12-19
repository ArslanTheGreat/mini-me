# Card look pass 16 round 08 - dark tier plate behind rarity word

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the tier word sat on a near-black strip with many thin rails, so the word did not pop as the second read at 320 px
- **Fix:** a 58 x 12 px dark Tier plate at 10, 92 with INK at 0.35 transparency, ZIndex 4 backs the tier word
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7549 -> 7643 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=7 PAGE_FEATURES=0 -> FACE_FEATURES=8 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round08.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. rarity strip, word colour, rank badge, rarity rails and subtle rarity cue kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
