# Card look pass 37 round 10 - Reveal top band cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Reveal top band ended at the right with no end cap, leaving the top right corner open.
- **Fix:** Add static Reveal top band cap right in `CLIENT` (BETA and map copies byte-identical). Fresh replacement round after origin pass 32 and 33 closed.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the right end of the top band.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass37_round04.py` fails first on the merged baseline without this cap, then passes after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map mine, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
