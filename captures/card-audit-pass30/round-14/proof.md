# Card look pass 30 round 14 - Description foot caps left and right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Description foot rail ended flat with no end caps, so both foot corners read open.
- **Fix:** Add static Description foot cap left and Description foot cap right inside sentenceBox at scale 0.032, 0.932 and 0.956, 0.932, size 0.012 x 0.056, FRAME_RIM at 0.55 and 0.7, ZIndex 2. Fix commit `f06938e78`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass30_round14.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; mine off limits untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
