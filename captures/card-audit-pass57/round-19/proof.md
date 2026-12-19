# Card audit pass 57 round 19 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round19.py`
- Fault: FindGround seam recheck ignores own ledge.
- Fix: The seam recheck passed {} so the newly added ledge was always found and the still nothing label unreachable. Recheck now ignores { folder } so both labels can occur.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
