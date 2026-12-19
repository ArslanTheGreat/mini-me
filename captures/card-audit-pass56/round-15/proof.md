# Card audit pass 56 round 15 (TEST ONLY)

- Test: `scripts/test/test_card_pass56_round15.py`
- Fault: FindGround step and lips match 2.8 slab.
- Fix: Step 2.8 x 1.4 x 2.8; lips 0.9 x 1.0 x 2.6 at +/-1.85 with named constants matching pass 55 slab and plinth.
- Fail-first: `captures/card-audit-pass56/fail-first.log` on clean base `e65305133`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass56/focused.log`: `Ran 20 tests OK`.
- Commit: `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
