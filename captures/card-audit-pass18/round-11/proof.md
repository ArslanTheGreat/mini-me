# Card look pass 18 round 11 - bold stone corner brackets on the detail card mount

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (detail panel):** The detail card mount used 1 px side lines only, so the full card above the page floated on the panel without matching bold corner frames.
- **Fix:** a loop adds eight static 2 px stone Detail mount bracket pieces at the four corners of the detail Card mount, 186, 176, 158 at 0.35 transparency, ZIndex 38
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. detail mock [before-detail.svg](before-detail.svg) -> [after-detail.svg](after-detail.svg) (6922 -> 7626 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Detail title plate', 'Detail rule bold'] -> ['Detail title plate', 'Detail rule bold', 'Detail mount bracket'].
- **Test:** `scripts/test/test_card_pass18_round11.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
