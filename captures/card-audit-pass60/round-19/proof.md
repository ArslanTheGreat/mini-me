# Card audit pass 60 round 19 (TEST ONLY)

- Test: `scripts/test/test_card_pass60_round19.py`
- Fault: A present detail girl still redraws cleanly after refresh and the cleanup runs first.
- Fix: The cleanup runs before the existing valid-id guard and openDetail(detailGirlId) for present girls.
- Fail-first: `captures/card-audit-pass60/fail-first.log` on clean base `67be96798`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `e0b598874`: `captures/card-audit-pass60/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `a69c6c710`; origin merge `e0b598874` keeping both sides of `5561ecbd3`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
