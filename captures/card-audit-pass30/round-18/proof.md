# Card look pass 30 round 18 - Page stat lip caps left and right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Page stat lip ran across the strip with no end caps, so both ends read open.
- **Fix:** Add static Page stat lip cap left and Page stat lip cap right on statStrip at scale 0.03, 0.72 and 0.955, 0.72, size 0.015 x 0.12, stone at 0.55, ZIndex 3. Fix commit `45f01c86e`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass30_round18.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; mine off limits untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
