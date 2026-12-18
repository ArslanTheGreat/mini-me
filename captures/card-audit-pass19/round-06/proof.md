# Card look pass 19 round 06 - Party edge mount lip

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The party edge card mounts had thin 1 px top marks, so the edge card read weaker than the bold binder mounts at 320 px.
- **Fix:** Add a static 2 px stone Edge mount lip at the top inside each edge mount, 186, 176, 158 at 0.45, ZIndex 1.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-binder.svg](before-binder.svg) -> [after-binder.svg](after-binder.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round06.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
