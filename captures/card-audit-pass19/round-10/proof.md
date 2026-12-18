# Card look pass 19 round 10 - Reveal mount foot band

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal mount had a bold top band but only a 1 px dark base line, so the lower mount edge looked weak on the black cinema backdrop.
- **Fix:** Add a static 2 px stone Reveal foot band at the bottom inside the reveal mount, 186, 176, 158 at 0.45, ZIndex 40.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-reveal.svg](before-reveal.svg) -> [after-reveal.svg](after-reveal.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round10.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
