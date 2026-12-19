# Card look pass 18 round 06 - bold stone band under the binder header

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (binder header):** The binder title, count and hint sat above a 1 px dark binder rule only, so the page top looked weak beside the bold cards below.
- **Fix:** a static 2 px stone Binder band sits at y 49 across the page margins in 186, 176, 158 at 0.45 transparency, ZIndex 31, just above the 1 px dark rule
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. binder mock [before-binder.svg](before-binder.svg) -> [after-binder.svg](after-binder.svg) (22851 -> 22939 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Mount bracket', 'Lead cap', 'Lead foot', 'Header line bold', 'Filter mark'] -> ['Mount bracket', 'Lead cap', 'Lead foot', 'Header line bold', 'Filter mark', 'Binder band'].
- **Test:** `scripts/test/test_card_pass18_round06.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
