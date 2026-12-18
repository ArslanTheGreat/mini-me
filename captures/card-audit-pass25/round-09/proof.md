# Card look pass 25 round 09 - Rarity divider cap top

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The rarity divider vertical line started at y 94 with no top cap, so its top end read open beside the rank badge.
- **Fix:** Add a static 3 x 1 stone Rarity divider cap top at x 67, y 93, FRAME_RIM at 0.55, ZIndex 4. Fix commit `966219098`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round09.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 621 tests OK (skipped=34)`; count mirror 2 OK at 7341; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
