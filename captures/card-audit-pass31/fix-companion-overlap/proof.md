# Card look pass 31 priority fix - companion card clear of the beam board at spawn

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. Real Studio Play proof on TahaLaptop is owed.

- **Fault:** At spawn the Mica Vale companion card at its old shoulder offsets covered the right side of the FOLLOW THE BEAMS board. The fault is in `projects/hidden-gems-beta/src/client/GirlCompanions.luau`, a card/client file this lane owns, so pass 31 fixes it here.
- **Fix:** Lowered the floating card offsets in `GirlCompanions.luau` from 3.2, 3.4, 4.4 / 4.4, 2.9, 6.6 / 5.6, 2.5, 8.2 to 3.8, 0.9, 4.4 / 5.0, 0.7, 6.6 / 6.2, 0.5, 8.2. The companion cards now sit lower right, clear of the board at eye level. `cardsOn = true` and the B toggle stay. Map copy matches. Fix commit `dd19b2d67`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass31_fix_companion_overlap.py` failed first on the old source, then passed after the fix. Failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 740 tests OK (skipped=34)`; BETA and map copies byte-identical.
- **Scope:** card/client source only; Boofy's read-only files, HUD, `SAVE-LOCK.md`, protected `Pickaxe.luau`, movement and NPC files untouched; card art untouched; no Studio writes, no save, no publish.
