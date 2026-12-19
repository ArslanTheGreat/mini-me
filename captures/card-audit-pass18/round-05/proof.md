# Card look pass 18 round 05 - selected family filter mark bar

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (binder filter row):** The selected family filter changed fill, stroke and font only, so at 320 px the selected filter had no fast visual mark at a glance.
- **Fix:** each family filter gets a static cream Filter mark bar 3 px high near the bottom edge, visible only on the selected button and toggled with the existing filter selection loop, 246, 240, 230 at 0.2 transparency, ZIndex 33
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. binder mock [before-binder.svg](before-binder.svg) -> [after-binder.svg](after-binder.svg) (22755 -> 22851 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Mount bracket', 'Lead cap', 'Lead foot', 'Header line bold'] -> ['Mount bracket', 'Lead cap', 'Lead foot', 'Header line bold', 'Filter mark'].
- **Test:** `scripts/test/test_card_pass18_round05.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
