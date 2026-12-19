# Card look pass 18 round 19 - stone ring around the companion card back medallion

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (companion card):** The new dark medallion had no bold edge, so its rectangle blurred into the dark companion card back.
- **Fix:** a static stone Back medallion ring UIStroke 1.5 px wide in 186, 176, 158 at 0.4 transparency now borders the medallion
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. companion mock [before-companion.svg](before-companion.svg) -> [after-companion.svg](after-companion.svg) (2599 -> 2731 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: ['Back medallion'] -> ['Back medallion', 'Back medallion ring'].
- **Test:** `scripts/test/test_card_pass18_round19.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
