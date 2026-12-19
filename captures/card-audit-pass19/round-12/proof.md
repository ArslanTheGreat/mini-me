# Card look pass 19 round 12 - Back medallion top highlight

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The companion back medallion had a dark core, ring and bar, but no quiet top highlight to give the plate depth at billboard size.
- **Fix:** Add a static stone Back medallion top highlight inside the medallion at scale 0.5, 0.18 size 0.3 by 0.04, 0.55 light, ZIndex 1.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-companion.svg](before-companion.svg) -> [after-companion.svg](after-companion.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass19_round12.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
