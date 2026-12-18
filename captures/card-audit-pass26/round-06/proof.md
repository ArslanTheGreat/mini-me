# Card look pass 26 round 06 - Bond track corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The bond track top rail ended at y 0.16 while the right side rail started at y 0.18, leaving the top right corner open.
- **Fix:** Add a static Bond track corner right inside bondTrack at scale 0.96, 0.16, size 0.02 x 0.02, FRAME_RIM at 0.6, ZIndex 4. Fix commit `49f031eaf`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round06.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 639 tests OK (skipped=34)`; count mirror 2 OK at 7409; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
