# Card look pass 24 round 03 - Text box top corner left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The text box top line started at x 10 while the side line sat at x 8, leaving a two pixel notch at the top left corner.
- **Fix:** Add a static 2 x 1 stone Text box top corner left at x 8, y 107, Color3.fromRGB(186, 176, 158) at 0.6, ZIndex 4. Fix commit `6561921b7`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round03.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 594 tests OK (skipped=34)`; count mirror 2 OK at 7273; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
