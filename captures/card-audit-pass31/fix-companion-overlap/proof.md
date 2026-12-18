# Card look pass 31 priority fix - companion card clear of the beam board at spawn

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. Real Studio Play proof on TahaLaptop is owed.

- **Fault:** At spawn the Mica Vale companion card at its old shoulder offsets covered the right side of the FOLLOW THE BEAMS board. The fault is in `projects/hidden-gems-beta/src/client/GirlCompanions.luau`, a card/client file this lane owns. Remote pass 30 already fixed the lead card offset; pass 31 keeps that lead fix and lowers the trailing cards too.
- **Fix:** Remote pass 30 moved the lead Mica card to 5.6, 1.2, 4.4. Pass 31 keeps that lead offset and lowers the other two cards to 5.0, 0.7, 6.6 and 6.2, 0.5, 8.2. All companion cards now sit lower right, clear of the board at eye level. `cardsOn = true` and the B toggle stay. Map copy matches. Fix commit `dd19b2d67`, merge `07ea24351`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass31_fix_companion_overlap.py` failed first on the old source, then passed after the fix. Failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies byte-identical.
- **Scope:** card/client source only; Boofy's read-only files, HUD, `SAVE-LOCK.md`, protected `Pickaxe.luau`, movement and NPC files untouched; card art untouched; no Studio writes, no save, no publish.
