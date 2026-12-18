# Card look pass 28 round 10 - Heritage plate corner bottom right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The heritage plate corner bottom right was missing, so the nearby plate or edge read open at that point.
- **Fix:** Add a static Heritage plate corner bottom right as pinned by round test 10. Fix commit `f0f7aa320`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass28_round10.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
