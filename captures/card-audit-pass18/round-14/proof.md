# Card look pass 18 round 14 - bold stone corner brackets on the reveal cinema mount

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (reveal cinema):** The reveal cinema mount had thin 1 px side lines only, so the large card sat on a soft frame that did not carry the bold binder corners into the cinema.
- **Fix:** a loop adds eight static 2 px stone Reveal mount bracket pieces at the four corners of the reveal mount, 186, 176, 158 at 0.35 transparency, ZIndex 40
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. reveal mock [before-reveal.svg](before-reveal.svg) -> [after-reveal.svg](after-reveal.svg) (3667 -> 4371 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: none -> ['Reveal mount bracket'].
- **Test:** `scripts/test/test_card_pass18_round14.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
