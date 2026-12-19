# Card look pass 26 round 16 - Detail foot corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The detail foot band ended at the inner pad while the side line sat at the panel edge, so the bottom right corner read open.
- **Fix:** Add a static 10 x 1 stone Detail foot corner right inside detailPanel at 12 px from the right, 9 px up from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `5aa7134b2`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round16.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 649 tests OK (skipped=34)`; count mirror 2 OK at 7419; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
