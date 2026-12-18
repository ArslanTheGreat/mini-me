# Card look pass 26 round 14 - Detail side corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The detail side line started below the header rule with a four pixel gap, so the right side read open under the header.
- **Fix:** Add a static 1 x 4 stone Detail side corner right inside detailPanel at 3 px from the right, y DETAIL_HEADER_H, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `81f0f50a6`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round14.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 647 tests OK (skipped=34)`; count mirror 2 OK at 7417; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
