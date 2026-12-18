# Card look pass 25 round 16 - Reveal name plate rail right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal name plate had top and bottom inner rails but no side rail at the right, so the name field read open inside the frame.
- **Fix:** Add a static Reveal name plate rail right inside cinemaNamePlate at 3 px from the right, 3 px down, size 1 x height - 6, Color3.fromRGB(186, 176, 158) at 0.75, ZIndex 40. Fix commit `5b639cb61`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round16.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 628 tests OK (skipped=34)`; count mirror 2 OK at 7348; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
