# Card look pass 18 round 17 - dark ink core behind the reveal cinema tap line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (reveal cinema):** The 14 px tap-to-skip line sat directly on the dim backdrop, so the hint could look muddy and easy to miss at 320 px.
- **Fix:** a static dark Reveal line plate 26 px high sits at x 12, y -48 from the bottom in INK 23, 19, 16 at 0.4 transparency, ZIndex 40, behind the reveal line
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. reveal mock [before-reveal.svg](before-reveal.svg) -> [after-reveal.svg](after-reveal.svg) (4558 -> 4657 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Reveal mount bracket', 'Reveal top band', 'Reveal name plate'] -> ['Reveal mount bracket', 'Reveal top band', 'Reveal name plate', 'Reveal line plate'].
- **Test:** `scripts/test/test_card_pass18_round17.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
