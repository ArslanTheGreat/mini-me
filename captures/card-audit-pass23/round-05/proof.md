# Card look pass 23 round 05 - Token plate foot rail

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The token medallion plate had a base line at y 11 but no inner foot rail above it, so the bottom edge read flat.
- **Fix:** Add a static 8 x 1 stone Token plate foot rail inside tokenPlate at x 3, y 10, FRAME_RIM at 0.6, ZIndex 5. Fix commit `52009c085`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass23_round05.py` failed first on the old source, then passed after the fix. Focused card suite OK (skipped=34); count mirror 2 OK at 7254; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
