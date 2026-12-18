# Card look pass 25 round 06 - Description foot corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The description box right line stopped at y 0.88 while the foot band started at y 0.94, leaving the bottom right corner open.
- **Fix:** Add a static Description foot corner right inside sentenceBox at scale 0.945, 0.88, size 0.015 x 0.06, FRAME_RIM at 0.7, ZIndex 2. Fix commit `71626f93b`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round06.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 618 tests OK (skipped=34)`; count mirror 2 OK at 7338; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
