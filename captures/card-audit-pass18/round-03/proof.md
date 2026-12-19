# Card look pass 18 round 03 - selected lead foot bar on the binder card

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (selected state):** The selected lead card had no bottom cue, so in a row of bold framed cards the cream rim alone could blur into the mount base.
- **Fix:** the lead branch adds a static cream Lead foot 4 px high, 16 px narrower than the mount, at the bottom inside edge of the selected card mount, 246, 240, 230 at 0.2 transparency, ZIndex 2
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. binder mock [before-binder.svg](before-binder.svg) -> [after-binder.svg](after-binder.svg) (22570 -> 22666 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Mount bracket', 'Lead cap'] -> ['Mount bracket', 'Lead cap', 'Lead foot'].
- **Test:** `scripts/test/test_card_pass18_round03.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
