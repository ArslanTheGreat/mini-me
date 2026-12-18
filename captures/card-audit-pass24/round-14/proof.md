# Card look pass 24 round 14 - Reveal name plate rail top

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal name plate had outer edge lines but no quiet inner rail at the top, so the name field read open inside the frame.
- **Fix:** Add a static Reveal name plate rail top inside cinemaNamePlate at 2 px inset, size width - 4 x 1, Color3.fromRGB(186, 176, 158) at 0.75, ZIndex 40. Fix commit `f8a5d316b`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass24_round14.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 605 tests OK (skipped=34)`; count mirror 2 OK at 7284; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
