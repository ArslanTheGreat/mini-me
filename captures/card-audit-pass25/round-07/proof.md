# Card look pass 25 round 07 - Page title corner left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page title start line stopped at y 0.16 while the title base sat at y 0.164, leaving the lower left corner open.
- **Fix:** Add a static Page title corner left at scale 0.066, 0.16, size 0.004 x 0.004, FRAME_RIM at 0.6, ZIndex 2. Fix commit `0251f290c`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round07.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 619 tests OK (skipped=34)`; count mirror 2 OK at 7339; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
