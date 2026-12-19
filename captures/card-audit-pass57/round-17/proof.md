# Card audit pass 57 round 17 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round17.py`
- Fault: FindTruth counts missing plinths as disagreeing.
- Fix: report set which = part missing without wrong += 1, so missing forms reported 0 disagree. Missing parts now increment wrong.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
