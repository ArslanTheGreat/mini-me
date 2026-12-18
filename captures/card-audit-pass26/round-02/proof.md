# Card look pass 26 round 02 - Rank badge back corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The rank badge back foot ended at x 16 while the back edge sat at x 17, leaving the bottom right corner open.
- **Fix:** Add a static 1 x 1 stone Rank badge back corner right inside rankBadgeBack at x 16, y 15, FRAME_RIM at 0.55, ZIndex 4. Fix commit `8de435fd9`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round02.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 635 tests OK (skipped=34)`; count mirror 2 OK at 7405; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
