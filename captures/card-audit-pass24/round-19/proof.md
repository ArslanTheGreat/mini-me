# Card look pass 24 round 19 - Chip placement position guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** placeRevealChip used gui.AbsolutePosition.X and Y raw in the narrow-phone position math, so a NaN or infinite gui offset flowed into UDim2.fromOffset.
- **Fix:** Read gui.AbsolutePosition into px and py, clamp non-finite values to 0, and use px and py in the narrow-phone chip position. Fix commit `e9c511a15`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round19.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 610 tests OK (skipped=34)`; count mirror 2 OK at 7289; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
