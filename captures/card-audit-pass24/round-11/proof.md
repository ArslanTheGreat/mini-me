# Card look pass 24 round 11 - Detail mount side foot right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The detail mount side lines stopped at y 2 from the bottom above the foot band with no side foot caps, so the lower right corner looked open.
- **Fix:** Add a static 1 x 1 stone Detail mount side foot right inside detailMount at x 1 from the right, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `95d225003`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round11.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 602 tests OK (skipped=34)`; count mirror 2 OK at 7281; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
