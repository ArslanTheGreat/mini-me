# Card look pass 27 round 03 - Heritage plate rail left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The heritage plate had top and base rails but no left side rail, so its inner frame read open on the left.
- **Fix:** Add a static Heritage plate rail left inside heritagePlate at scale 0.02, 0.14, size 0.02 x 0.72, FRAME_RIM at 0.6, ZIndex 5. Fix commit `a8eb9084f`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass27_round03.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 657 tests OK (skipped=34)`; count mirror 2 OK at 7462; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
