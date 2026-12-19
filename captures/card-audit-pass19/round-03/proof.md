# Card look pass 19 round 03 - Token plate base line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The round shape token plate had a top highlight but no lower inner line, so the 14 px plate read as a soft disc.
- **Fix:** Add a static 1 px dark Plate base line at x 3, y 11 inside the token plate, 23, 19, 16 at 0.55, ZIndex 5.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round03.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
