# Card look pass 29 round 17 - Page base caps left and right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Page base bar and edges ended flat with no end caps, so both page foot corners read open.
- **Fix:** Add static Page base cap left and Page base cap right on page at scale 0.057, 0.975 and 0.937, 0.975, size 0.006 x 0.018, FRAME_RIM at 0.5, ZIndex 3. Fix commit `ace10868d`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass29_round17.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; mine off limits untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
