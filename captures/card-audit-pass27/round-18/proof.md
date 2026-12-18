# Card look pass 27 round 18 - Detail rule bold cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The detail bright header rule ended at the inner pad with no right cap, so its end read open under the header.
- **Fix:** Add a static 3 x 4 stone Detail rule bold cap right inside detailRuleBold at 3 px from the right, y -1, Color3.fromRGB(186, 176, 158) at 0.55, ZIndex 39. Fix commit `8ce24dc94`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass27_round18.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 672 tests OK (skipped=34)`; count mirror 2 OK at 7477; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
