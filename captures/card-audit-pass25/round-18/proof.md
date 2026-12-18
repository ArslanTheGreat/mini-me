# Card look pass 25 round 18 - Reveal chip bottom rail

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** The reveal chip had a rounded stroke but no quiet inner rail at the bottom, so the chip face read plain next to the finished frames.
- **Fix:** Add a static Reveal chip bottom rail inside revealChip at 8 px left inset, 3 px up from the bottom, size width - 16 x 1, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 40. Fix commit `c9609ddc6`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass25_round18.py` failed first on the old source, then passed after the fix. Focused card suite `Ran 630 tests OK (skipped=34)`; count mirror 2 OK at 7350; BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion hidden by default with B.
