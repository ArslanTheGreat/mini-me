# Card look pass 29 round 06 - Rank badge corner bottom right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only. Pass 28 stays closed and untouched.

- **Fault / gap:** The rank badge right side stopped at y 11 while the foot rail sat at y 12, leaving the bottom right corner open.
- **Fix:** Add a static FRAME_RIM Rank badge corner bottom right inside rankBadge at 12, 11, 1 x 1 at 0.6, ZIndex 6. Fix commit `d1970476f`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass29_round06.py` failed first on the old source, then passed after the fix. Focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; neutral stone 186,176,158 and ink 23,19,16; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hides with B.
