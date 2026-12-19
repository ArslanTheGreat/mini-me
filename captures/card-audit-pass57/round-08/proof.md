# Card audit pass 57 round 08 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round08.py`
- Fault: playReveal refuses to replace an open cinema.
- Fix: playReveal could reset cinemaToken and clear a live reveal if called while cinema is open. It now returns false when cinema.Visible and returns true on a real start.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
