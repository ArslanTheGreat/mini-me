# Card look pass 21 round 01 - Name plate left inner line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The name plate had top and base lines but no left inner edge, so the name block read open on the left at 320 px.
- **Fix:** Add a static 1 px stone Name plate left line at x 10, y 12, 1 by 21, FRAME_RIM at 0.65, ZIndex 4. Fix commit `be6d42f9d`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass21_round01.py` failed first on the old source, then passed after the fix. Focused card suite OK (skipped=34); count mirror 2 OK at 7124; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
