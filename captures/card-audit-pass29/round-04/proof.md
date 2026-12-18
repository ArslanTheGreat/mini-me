# Card look pass 29 round 04 - Detail foot band cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Detail foot band ran to its right edge with no end cap, so the right end read open.
- **Fix:** Add a static Detail foot band cap right at right DETAIL_PAD + 3, 7 from the bottom, 3 x 2, stone at 0.45, ZIndex 39. Fix commit `7df0d8efe`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass29_round04.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; mine off limits untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
