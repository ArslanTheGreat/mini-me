# Card look pass 19 round 15 - Escape clears detail id

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The Escape key closed the detail panel but left detailGirlId set, so a later refresh could reopen the detail.
- **Fix:** Clear detailGirlId on any Escape press before the detail-first close branch runs.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-detail.svg](before-detail.svg) -> [after-detail.svg](after-detail.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round15.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
