# Card look pass 25 round 08 - Page title corner right

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The page title end line stopped at y 0.16 while the title base sat at y 0.164, leaving the lower right corner open.
- **Fix:** Add a static Page title corner right at scale 0.934, 0.16, size 0.004 x 0.004, FRAME_RIM at 0.6, ZIndex 2. Fix commit `4546eb894`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round08.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 620 tests OK (skipped=34)`; count mirror 2 OK at 7340; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
