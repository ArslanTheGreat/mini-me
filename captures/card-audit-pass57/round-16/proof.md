# Card audit pass 57 round 16 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round16.py`
- Fault: Same party swap is a no-op.
- Fix: Cards.setParty pushed and saved even when the cleaned party equalled the current party. It normalizes s.party, compares order and count, and returns true with no push/persist when identical.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
