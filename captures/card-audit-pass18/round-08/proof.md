# Card look pass 18 round 08 - full 2 px dark foot on binder mounts

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (binder grid):** The binder mount base line was 1 px and faded to 0.55, so the bottom of each mount was muddy against the dark scroll background at 320 px.
- **Fix:** a static 2 px dark Mount foot now fills the bottom border of each binder mount at x 2, card height + 2, card width, 23, 19, 16 at 0.15 transparency, ZIndex 1
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. binder mock [before-binder.svg](before-binder.svg) -> [after-binder.svg](after-binder.svg) (23464 -> 23989 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Mount bracket', 'Lead cap', 'Lead foot', 'Header line bold', 'Filter mark', 'Binder band', 'Mount lip'] -> ['Mount bracket', 'Lead cap', 'Lead foot', 'Header line bold', 'Filter mark', 'Binder band', 'Mount lip', 'Mount foot'].
- **Test:** `scripts/test/test_card_pass18_round08.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
