# Card audit pass 57 round 20 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round20.py`
- Fault: FindGround dead non-table ignore branch removed.
- Fix: solidGroundAt had an unreachable type(ignore) ~= table branch because every caller passes a table. Removed the branch and assign ignore directly.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
