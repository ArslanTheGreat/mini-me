# Card look pass 27 round 06 - Page pill rail right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The ability pill had top and base inner rails but no right side rail, so the pill face read open inside its stroke.
- **Fix:** Add a static Page pill rail right inside pill at scale 0.93, 0.22, size 0.02 x 0.58, FRAME_RIM at 0.65, ZIndex 4. Fix commit `11ca9e3a0`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass27_round06.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 660 tests OK (skipped=34)`; count mirror 2 OK at 7465; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
