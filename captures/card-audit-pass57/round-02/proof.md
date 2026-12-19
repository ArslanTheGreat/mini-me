# Card audit pass 57 round 02 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round02.py`
- Fault: Duplicate pending reveal is ignored once.
- Fix: A repeated Reveal for an already queued girl appended duplicates. Queue insertion checks table.find and same-front reveals refresh the existing chip only.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
