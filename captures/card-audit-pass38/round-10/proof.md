# Card look pass 38 round 20 - Description strap corner bottom right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The description strap bottom right corner stayed open where the bottom cap and side cap met.
- **Fix:** Add static Description strap corner bottom right in `ART` (BETA and map copies byte-identical).
- **What to look for:** At 320 px, the bottom right corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass38_round10.py` must fail first on the old source, then pass after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map mine, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
