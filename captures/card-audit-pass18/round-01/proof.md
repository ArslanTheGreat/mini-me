# Card look pass 18 round 01 - bold stone corner brackets on binder mounts

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (binder grid):** Binder card mounts at 320 px had only thin 1 px stone edges, so several cards in the grid read as loose tiles with soft corners.
- **Fix:** a loop adds eight static 2 px stone Mount bracket pieces at the four corners of each 100 x 144 binder Card mount, 186, 176, 158 at 0.4 transparency, ZIndex 1
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. binder mock [before-binder.svg](before-binder.svg) -> [after-binder.svg](after-binder.svg) (18262 -> 22474 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: none -> ['Mount bracket'].
- **Test:** `scripts/test/test_card_pass18_round01.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
