# Card look pass 22 round 02 - Token plate left inner line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The token medallion plate had top and base lines but no left inner line, so the plate read open on the left.
- **Fix:** Add a static 1 x 6 stone Token plate left line inside tokenPlate at x 2, y 4, FRAME_RIM at 0.6, ZIndex 5. Fix commit `42fe2274a`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass22_round02.py` failed first on the old source, then passed after the fix. Focused card suite OK (skipped=34); count mirror 2 OK at 7198; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
