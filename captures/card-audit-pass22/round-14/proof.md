# Card look pass 22 round 14 - Detail mount foot inner line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The detail mount had a bold foot but no quiet inner line above it, so the foot looked thick against the panel.
- **Fix:** Add a static 1 px stone Detail mount foot line inside the detail mount at 4 px insets, transparency 0.75, ZIndex 38. Fix commit `3252e2339`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass22_round14.py` failed first on the old source, then passed after the fix. Focused card suite OK (skipped=34); count mirror 2 OK at 7210; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
