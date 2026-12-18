# Card look pass 25 round 19 - Draw name control fallback guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** When g.name was blank or control-only and g.id was a string with control characters, draw fell back to the raw id without cleaning it, so control bytes reached the name label.
- **Fix:** After the existing id fallback, clean control characters from displayName and fall back to ? if nothing visible remains before the zone name is read. Fix commit `ca16b481f`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round19.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 631 tests OK (skipped=34)`; count mirror 2 OK at 7351; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
