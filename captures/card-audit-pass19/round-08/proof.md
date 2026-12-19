# Card look pass 19 round 08 - Detail panel left side rail

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The card detail panel had top and foot bands but no side rails along the scroll body, so the panel edge read open at 320 px.
- **Fix:** Add a static 1 px stone Detail side left rail inside the detail panel at x 2 below the header, 186, 176, 158 at 0.7, ZIndex 38.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-detail.svg](before-detail.svg) -> [after-detail.svg](after-detail.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round08.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
