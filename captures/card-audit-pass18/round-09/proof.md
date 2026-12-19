# Card look pass 18 round 09 - dark ink core behind the detail header title

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Flow fault at 320 px (detail panel):** The detail header title sat on the panel bevel only, so the 12 px CARD name could look muddy when the card page below was bright.
- **Fix:** a static dark Detail title plate 27 px high sits behind the detail title from x DETAIL_PAD - 4, y 4, INK 23, 19, 16 at 0.35 transparency, ZIndex 38
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. detail mock [before-detail.svg](before-detail.svg) -> [after-detail.svg](after-detail.svg) (6736 -> 6834 bytes) drawn at 320 x 568 with the bold frames and dark ink cores together. Rendered pass 18 feature set: none -> ['Detail title plate'].
- **Test:** `scripts/test/test_card_pass18_round09.py` failed first on the old source in the pass 18 failing-first run, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B. Existing frame shape, ink cores and sizes kept; no gold, purple or rainbow frame and no halo. SVG files are synthetic mockups, not Studio Play frames.
