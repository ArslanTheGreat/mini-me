# Card look pass 31 round 01 - Title lip cap left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Title lip stopped short of the left title post, leaving an open notch at the left end.
- **Fix:** Add static Title lip cap left in `ART` (BETA and map copies byte-identical).
- **What to look for:** The small card face at the top of a card: the left end of the title lip now meets the left post with a tiny stone cap.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass31_round01.py` must fail first on the old source, then pass after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map mine, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
