# Card look pass 19 round 17 - Edge tap valid id guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** An edge card tap callback could clone the party list and call SetParty with a table or non-finite girl id.
- **Fix:** Return early from the edge card tap callback when girl.id is not a string or finite number.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-binder.svg](before-binder.svg) -> [after-binder.svg](after-binder.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round17.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
