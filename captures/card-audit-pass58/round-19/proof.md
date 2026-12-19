# Card audit pass 58 round 19 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round19.py`
- Fault: Loading a saved party no longer grants ownership.
- Fix: saved() set c.met[id] = true for each saved party id, unlocking unowned cards on rejoin. Removed that grant.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
