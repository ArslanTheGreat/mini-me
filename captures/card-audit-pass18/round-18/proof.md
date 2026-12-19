# Card look pass 18 round 18 - dark ink core medallion on the companion card back

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (companion card):** The companion card back had corners and inset lines only, so its center read empty and muddy on the floating billboard at a distance.
- **Fix:** a static dark Back medallion 0.32 by 0.20 of the card back sits at center, 26, 22, 20 at 0.25 transparency, ZIndex 0
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. companion mock [before-companion.svg](before-companion.svg) -> [after-companion.svg](after-companion.svg) (2500 -> 2599 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: none -> ['Back medallion'].
- **Test:** `scripts/test/test_card_pass18_round18.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
