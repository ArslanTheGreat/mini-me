# Card audit pass 57 round 05 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round05.py`
- Fault: Collection page refuses to open under the reveal cinema.
- Fix: openPage had no cinema guard, so a find prompt/card open could layer the page under the reveal. openPage returns false while cinema is visible or HG_RevealCardOpen is true.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
