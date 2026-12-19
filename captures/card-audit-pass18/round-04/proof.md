# Card look pass 18 round 04 - bold stone tier header line in the binder

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (binder grid):** Each tier header sat above a 1 px dark rule only, so the 12 px tier name did not separate clearly from the first row of bold cards at 320 px.
- **Fix:** a static 2 px stone Header line bold spans the tier block at y 20 in 186, 176, 158 at 0.45 transparency, ZIndex 32, just above the first card row
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. binder mock [before-binder.svg](before-binder.svg) -> [after-binder.svg](after-binder.svg) (22666 -> 22755 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Mount bracket', 'Lead cap', 'Lead foot'] -> ['Mount bracket', 'Lead cap', 'Lead foot', 'Header line bold'].
- **Test:** `scripts/test/test_card_pass18_round04.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
