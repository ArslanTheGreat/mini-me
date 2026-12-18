# Card look pass 26 round 20 - Name size non-string guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** getNameSize turned a non-string name into text with tostring and measured it, so a boolean or table name could pick a larger name size instead of the 13 px fallback.
- **Fix:** Before the name is cleaned, return CardArt.NAME_MIN when name is not a string, so only real string names are measured. Fix commit `8cd13213b`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round20.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 654 tests OK (skipped=34)`; count mirror 2 OK at 7424; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
