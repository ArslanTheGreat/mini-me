# Card look pass 19 round 13 - Detail refresh valid id guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** refreshAllNow reopened the detail panel for any non-nil detailGirlId, including a table or non-finite number.
- **Fix:** Reopen detail on refresh only when detailGirlId is a string or a finite number.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-detail.svg](before-detail.svg) -> [after-detail.svg](after-detail.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round13.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
