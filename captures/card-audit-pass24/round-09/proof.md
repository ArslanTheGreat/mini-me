# Card look pass 24 round 09 - Heritage plate base rail

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The heritage plate had no inner base rail, so the bottom edge fell away into the page base.
- **Fix:** Add a static Heritage plate base rail inside heritagePlate at scale 0.02, 0.90, size 0.96 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `1b0ef5aba`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round09.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 600 tests OK (skipped=34)`; count mirror 2 OK at 7279; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
