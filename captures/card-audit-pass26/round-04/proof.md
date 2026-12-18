# Card look pass 26 round 04 - Facts plate base rail

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The facts plate on the tap page had no quiet base rail, so the facts slab ended without a stone foot.
- **Fix:** Add a static Facts plate base rail inside factsPlate at scale 0.02, 0.90, size 0.96 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `73b9166bb`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass26_round04.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 637 tests OK (skipped=34)`; count mirror 2 OK at 7407; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
