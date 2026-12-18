# Card look pass 16 round 20 - bold stone page base bar and pass 16 guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Glance fault at 320 px:** the page bottom edge was a 1 px base line, so the page frame did not close as boldly as the card frame at 320 px
- **Fix:** a 0.014 high stone Page base bar at 0.06, 0.975, 0.88 wide in 186, 176, 158 at 0.35 transparency, ZIndex 3 closes the page bottom; pass 16 guard confirms parity, no banned finish, BuilderSans only, one TextScaled = true, radius 2, no gold client, all pass 15 and pass 16 tokens, cardsOn false and 20 pass 16 tests
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. Card face mock [before-face.svg](before-face.svg) -> [after-face.svg](after-face.svg) (8075 -> 8075 bytes) at 288 px wide (3x 96 px). Description page mock [before-page.svg](before-page.svg) -> [after-page.svg](after-page.svg) (4389 -> 4477 bytes) at 320 px wide. Rendered pass 16 feature counts: FACE_FEATURES=13 PAGE_FEATURES=6 -> FACE_FEATURES=13 PAGE_FEATURES=7 .
- **Test:** `scripts/test/test_card_pass16_round20.py` failed first on the old source in the pass 16 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt. page base, corners, top lip, bottom frame and one TextScaled = true helper kept; no new shape. SVG files are synthetic mockups, not Studio Play frames.
