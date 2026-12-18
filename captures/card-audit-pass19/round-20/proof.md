# Card look pass 19 round 20 - Page base edge line plus pass 19 guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The tap page base bar ended without a dark edge line, and pass 19 had no single guard for parity, polish rules, markers and all 20 tests.
- **Fix:** Add a static 1 px dark Page base edge at scale 0.06, 0.990 size 0.88 by 0.003, 0.55 dark, ZIndex 2; add the pass 19 guard test.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round20.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
