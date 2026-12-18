# Card look pass 28 round 01 - Bond line plate top rail

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The bond line plate had rails left and right but no top rail, so the top edge read open around the level and bond line text.
- **Fix:** Add a static Bond line plate top rail inside bondLinePlate at scale 0.02, 0.06, size 0.96 x 0.04, TITLE_HIGHLIGHT_INK at 0.55, ZIndex 5. Fix commit `387d14e8e`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass28_round01.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
