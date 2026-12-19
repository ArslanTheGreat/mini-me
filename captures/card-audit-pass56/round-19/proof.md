# Card audit pass 56 round 19 (TEST ONLY)

- Test: `scripts/test/test_card_pass56_round19.py`
- Fault: FindTruth label lift named and matches GirlCards.
- Fix: Added FIND_LABEL_LIFT = 3.4 and used it for StudsOffset; matches GirlCards FIND_LABEL_LIFT.
- Fail-first: `captures/card-audit-pass56/fail-first.log` on clean base `e65305133`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass56/focused.log`: `Ran 20 tests OK`.
- Commit: `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
