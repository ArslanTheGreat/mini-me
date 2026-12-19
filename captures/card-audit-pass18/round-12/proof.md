# Card look pass 18 round 12 - bold stone foot band in the detail panel

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (detail panel):** The detail panel bottom had a thin dark foot only, so the panel base faded into the dim overlay at 320 px.
- **Fix:** a static 2 px stone Detail foot band sits 7 px above the panel bottom in 186, 176, 158 at 0.45 transparency, ZIndex 39
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. detail mock [before-detail.svg](before-detail.svg) -> [after-detail.svg](after-detail.svg) (7626 -> 7715 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Detail title plate', 'Detail rule bold', 'Detail mount bracket'] -> ['Detail title plate', 'Detail rule bold', 'Detail mount bracket', 'Detail foot band'].
- **Test:** `scripts/test/test_card_pass18_round12.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
