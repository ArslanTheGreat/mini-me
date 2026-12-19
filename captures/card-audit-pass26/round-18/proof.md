# Card look pass 26 round 18 - Detail title plate rail right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The detail title plate had top and bottom inner rails but no right side rail, so the title field read open inside the header.
- **Fix:** Add a static Detail title plate rail right inside detailTitlePlate at 7 px from the right, y 3, size 1 x height - 6, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 39. Fix commit `4336846ff`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round18.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 651 tests OK (skipped=34)`; count mirror 2 OK at 7421; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
