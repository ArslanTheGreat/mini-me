# Card look pass 24 round 05 - Rank badge back foot

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The rank badge back had rounded corners but no quiet foot line, so the badge bottom faded into the art edge.
- **Fix:** Add a static 14 x 1 stone Rank badge back foot inside rankBadgeBack at x 2, y 15, FRAME_RIM at 0.55, ZIndex 4. Fix commit `e0e4bc88c`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round05.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 596 tests OK (skipped=34)`; count mirror 2 OK at 7275; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
