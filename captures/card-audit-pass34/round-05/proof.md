# Card look pass 34 round 15 - Reveal mount foot left

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Reveal mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Reveal mount foot left in `CLIENT` (BETA and map copies byte-identical).
- **What to look for:** The bottom of the full-screen reveal mount: a small stone cap now closes the left end of the thin foot line.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass34_round15.py` must fail first on the old source, then pass after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map mine, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
