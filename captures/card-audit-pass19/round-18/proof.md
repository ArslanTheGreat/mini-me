# Card look pass 19 round 18 - Announce chip print id cleanup

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** announceCard printed the raw girl id, so control characters from a string id could enter the Output log.
- **Fix:** Clean control characters from the girl id in the announceCard ready print with a printId string.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-reveal.svg](before-reveal.svg) -> [after-reveal.svg](after-reveal.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round18.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
