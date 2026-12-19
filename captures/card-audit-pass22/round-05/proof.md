# Card look pass 22 round 05 - Rank badge side right cap

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The rank badge had a left side cap but no right side cap, so the badge edge read unbalanced.
- **Fix:** Add a static 1 x 8 stone Rank badge side right cap inside rankBadge at x 12, y 3, FRAME_RIM at 0.6, ZIndex 6. Fix commit `3a58c91a0`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass22_round05.py` failed first on the old source, then passed after the fix. Focused card suite OK (skipped=34); count mirror 2 OK at 7201; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
