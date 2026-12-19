# Card audit pass 56 round 17 (TEST ONLY)

- Test: `scripts/test/test_card_pass56_round17.py`
- Fault: FindGround top comment current existing plinth behavior.
- Fix: Top comment now explains it protects existing Find plinth parts and GirlCards builds normal flush slabs after it.
- Fail-first: `captures/card-audit-pass56/fail-first.log` on clean base `e65305133`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass56/focused.log`: `Ran 20 tests OK`.
- Commit: `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
