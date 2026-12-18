# Card look pass 24 round 18 - Awaits picture non-string id guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** CardArt.awaitsPicture rejected only a non-table row, so a table row with a non-string id (boolean, table or number) still walked all 22 pending string ids even though none can match.
- **Fix:** Return false early when g.id is not a string, before the pending list walk. Fix commit `c6b93c412`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round18.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 609 tests OK (skipped=34)`; count mirror 2 OK at 7288; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
