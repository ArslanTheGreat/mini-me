# Card companion default fix - floating shoulder card shown in normal play (TEST ONLY)

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** `projects/hidden-gems-beta/src/client/GirlCompanions.luau` and its byte-identical map copy had `local cardsOn = false`, so the floating shoulder card was hidden in normal play until the player pressed B.
- **Fix:** Set `local cardsOn = true` in both `GirlCompanions.luau` copies. The B key toggle (`cardsOn = not cardsOn`) stays both ways. The overlay rule stays: cards hide behind `overlayOpen()` for the reveal card, the cinema, the Deep Well reveal and an open edge panel (`local show = cardsOn and not overlayOpen()` in redraw, B toggle and RenderStepped).
- **Pins:** Updated all 21 tests/pins that asserted `local cardsOn = false`, plus the current UI contract in `docs/CARD-UI-SPEC.md`; added failing-first test `scripts/test/test_card_companions_default.py`. Fix commit `045a84b71`.
- **Proof logs:** [failing-first.log](failing-first.log) (`Ran 1 test, FAILED (failures=1)` before the fix), [focused-pass.log](focused-pass.log) (new test `Ran 1 test OK`; focused card `Ran 676 tests OK (skipped=34)`; map pins `Ran 5 tests OK (skipped=2)` after the fix).
- **Copies:** `cmp projects/hidden-gems-beta/src/client/GirlCompanions.luau projects/hidden-gems/Client/GirlCompanions.luau` clean (byte-identical).
- **Studio:** Guardian must push `GirlCompanions.luau` into BETA Studio Edit and verify bytes; no save and no publish. Play check owed on TahaLaptop: floating shoulder card visible in normal play, B toggles off and on, card hides over reveal cards, cinema, Deep Well reveal and open edge panel.
- **Scope:** TEST ONLY; Boofy's 13 read-only files, protected `Pickaxe.luau`, `SAVE-LOCK.md`, map, movement, HUD, lighting and NPC source untouched; R6 only, no R15; movement stays closed.
