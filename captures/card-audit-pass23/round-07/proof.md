# Card look pass 23 round 07 - Page band edge cap

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page band edge had a foot cap at y 0.955 but no top cap at y 0.04, so the slim edge line read open at the top.
- **Fix:** Add a static 0.004 x 0.005 stone Page band edge cap at x 0.044, y 0.04, Color3.fromRGB(186, 176, 158) at 0.45, ZIndex 3. Fix commit `3784e05d5`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass23_round07.py` failed first on the old source, then passed after the fix. Focused card suite OK (skipped=34); count mirror 2 OK at 7256; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
