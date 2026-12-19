# Card audit pass 56 round 16 (TEST ONLY)

- Test: `scripts/test/test_card_pass56_round16.py`
- Fault: FindGround Y offsets flush base under plinth center.
- Fix: Step center p.Y - (FIND_PLINTH_LIFT + FIND_GROUND_LIFT) = p.Y - 0.9; lip center p.Y - (FIND_PLINTH_LIFT + FIND_LIP_LIFT) = p.Y - 0.7; tops flush at plinth base.
- Fail-first: `captures/card-audit-pass56/fail-first.log` on clean base `e65305133`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass56/focused.log`: `Ran 20 tests OK`.
- Commit: `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
