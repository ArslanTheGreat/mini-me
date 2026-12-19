# Card look pass 19 round 11 - Reveal name plate edge

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal name plate had a dark ink core but no stone edge cue, so the left side of the name block floated on the black cinema backdrop.
- **Fix:** Add a static 2 px stone Reveal name edge on the left side of the reveal name plate, 186, 176, 158 at 0.45, ZIndex 41.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-reveal.svg](before-reveal.svg) -> [after-reveal.svg](after-reveal.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round11.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
