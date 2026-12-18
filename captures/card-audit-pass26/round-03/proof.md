# Card look pass 26 round 03 - Facts plate top rail

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The facts plate on the tap page had no quiet top rail, so the facts text sat in a plain dark slab.
- **Fix:** Add a static Facts plate top rail inside factsPlate at scale 0.02, 0.06, size 0.96 x 0.04, TITLE_HIGHLIGHT_INK at 0.55, ZIndex 5. Fix commit `fec8a1631`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round03.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 636 tests OK (skipped=34)`; count mirror 2 OK at 7406; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
