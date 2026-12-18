# Card look pass 20 round 20 - Back medallion foot line plus pass 20 guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The companion back medallion had a top highlight but no dark foot line, and pass 20 had no single guard for parity, polish rules and all 20 tests.
- **Fix:** Add a static dark Back medallion foot line inside the medallion at scale 0.5, 0.82, 23, 19, 16 at 0.35, ZIndex 1; add the pass 20 guard test. Fix commit `e0496b7b3`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass20_round20.py` failed first on the old source, then passed after the fix. Focused card suite OK (skipped=34); count mirror 2 OK at 7083; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
