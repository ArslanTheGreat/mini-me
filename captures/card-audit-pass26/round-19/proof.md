# Card look pass 26 round 19 - Reveal chip side rail left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal chip had top and bottom inner rails but no left side rail, so the chip face read open at its left edge.
- **Fix:** Add a static Reveal chip side rail left inside revealChip at 6 px from the left, 10 px down, size 1 x height - 20, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 40. Fix commit `de861468b`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round19.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 652 tests OK (skipped=34)`; count mirror 2 OK at 7422; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
