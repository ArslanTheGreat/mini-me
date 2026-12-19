# Card look pass 16 round 03 - bold name bar under title

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the name row had no broad tier-colour anchor, so at 320 px the title and tier did not read as one pair
- **Fix:** a 3 px high Name bar 80 wide at 8, 33 in rank.colour at 0.4 transparency, ZIndex 3 runs under the card name
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (7147 -> 7232 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (3858 -> 3858 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=2 PAGE_FEATURES=0 -> FACE_FEATURES=3 PAGE_FEATURES=0 .
- **Test:** `scripts/test/test_card_pass16_round03.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. name plate, title edge, title accent, title rule and one 8 px frame shape kept; subtle rarity cue only. SVG files are synthetic mockups, not Studio Play frames.
