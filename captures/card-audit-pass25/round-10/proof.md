# Card look pass 25 round 10 - Rarity divider cap bottom

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The rarity divider vertical line ended at y 102 with no bottom cap, so its foot read open beside the rank badge.
- **Fix:** Add a static 3 x 1 stone Rarity divider cap bottom at x 67, y 102, FRAME_RIM at 0.55, ZIndex 4. Fix commit `681af4c15`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round10.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 622 tests OK (skipped=34)`; count mirror 2 OK at 7342; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
