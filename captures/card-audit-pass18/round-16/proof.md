# Card look pass 18 round 16 - dark ink core behind the reveal cinema name

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (reveal cinema):** The 26 px reveal name sat on the dim backdrop with a stroke only, so the name could look thin over a bright reveal card bottom.
- **Fix:** a static dark Reveal name plate 78 px high sits below the card in the name zone at x 12, INK 23, 19, 16 at 0.35 transparency, ZIndex 40, behind the name
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. reveal mock [before-reveal.svg](before-reveal.svg) -> [after-reveal.svg](after-reveal.svg) (4459 -> 4558 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Reveal mount bracket', 'Reveal top band'] -> ['Reveal mount bracket', 'Reveal top band', 'Reveal name plate'].
- **Test:** `scripts/test/test_card_pass18_round16.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
