# Card audit pass 58 round 06 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round06.py`
- Fault: Prism tier chip resets the collection scroll to the top.
- Fix: Switching tier chip kept the old deep scroll position. The tier handler now calls scrollTopForFilter before drawPageNow; Prism has 2 cards and 1 row.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
