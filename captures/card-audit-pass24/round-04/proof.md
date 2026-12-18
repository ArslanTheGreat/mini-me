# Card look pass 24 round 04 - Text box top corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The text box top line ended at x 86 while the right line sat at x 87, leaving a notch at the top right corner.
- **Fix:** Add a static 2 x 1 stone Text box top corner right at x 86, y 107, Color3.fromRGB(186, 176, 158) at 0.6, ZIndex 4. Fix commit `008e44299`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round04.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 595 tests OK (skipped=34)`; count mirror 2 OK at 7274; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
