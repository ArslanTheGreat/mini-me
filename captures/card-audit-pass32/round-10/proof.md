# Card look pass 32 round 10 - Mount foot cap right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Mount foot line stopped short of the right side with no end cap, so the foot line read open.
- **Fix:** Add static Mount foot cap right in `CLIENT` M (BETA and map copies byte-identical). Replacement round after origin pass 31 overlapped binder rule caps.
- **What to look for:** The bottom of each card mount in the collection grid: a small stone cap now closes the right end of the thin foot line.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass32_round10.py` fails first on the merged baseline without this cap, then passes after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map mine, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
