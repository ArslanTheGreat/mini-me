# Card look pass 29 round 19 - Page title lip caps left and right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Page title lip ended before the title side rails with no end caps, so both ends read open.
- **Fix:** Add static Page title lip cap left and Page title lip cap right on page at scale 0.060, 0.144 and 0.930, 0.144, size 0.010 x 0.020, stone at 0.5, ZIndex 2. Fix commit `5bfa10c1e`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass29_round19.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; mine off limits untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
