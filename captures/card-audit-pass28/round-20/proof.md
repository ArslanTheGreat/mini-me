# Card look pass 28 round 20 - Ability blank fallback guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The ability label read blank when the ability text was control-only or whitespace-only, because control cleanup ran before any visible check.
- **Fix:** Guard abilityParts after control cleanup: when the raw ability is non-empty and the cleaned text has no visible character, set it to `?` so the ability pill and sentence stay visible; a missing ability stays blank. Fix commit `5c2161984`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass28_round20.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
