# Card look pass 24 round 17 - Reveal line edge right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal line plate had top and bottom edge lines but no side edge lines, so the hint strip read open at the right.
- **Fix:** Add a static 1 x 24 stone Reveal line edge right inside cinemaLinePlate at x 7 px from the right, y 1, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 41. Fix commit `0c9598d38`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round17.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 608 tests OK (skipped=34)`; count mirror 2 OK at 7287; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
