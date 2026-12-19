# Card look pass 25 round 13 - Detail title plate rail top

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The detail title plate had no quiet inner rail at the top, so the title field read open inside the header.
- **Fix:** Add a static Detail title plate rail top inside detailTitlePlate at 6 px left inset, 2 px down, size width - 12 x 1, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 39. Fix commit `685394999`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round13.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 625 tests OK (skipped=34)`; count mirror 2 OK at 7345; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
