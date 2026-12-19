# Card audit pass 57 round 06 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round06.py`
- Fault: Detail card refuses to open under the reveal cinema.
- Fix: openDetail had no cinema guard. It now returns false before changing detail state while cinema is visible.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
