# Card look pass 25 round 12 - Edge mount corner bottom right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The edge mount side line and foot band met without a quiet outer corner piece, so the bottom right corner read open on the party edge.
- **Fix:** Add a static 1 x 2 stone Edge mount corner bottom right inside edgeMount at x 1 from the right, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 1. Fix commit `930e7a7db`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round12.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 624 tests OK (skipped=34)`; count mirror 2 OK at 7344; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
