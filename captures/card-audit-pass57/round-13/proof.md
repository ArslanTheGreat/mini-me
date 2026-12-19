# Card audit pass 57 round 13 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round13.py`
- Fault: Changed card swap redraw is guarded and visibility applied.
- Fix: GirlCompanions changedEvent called redraw unprotected. It now pcalls redraw, prints a safe skip line, and always calls applyCardVisibility after a card swap.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
