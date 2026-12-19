# Card audit pass 60 round 03 (TEST ONLY)

- Test: `scripts/test/test_card_pass60_round03.py`
- Fault: A second find tapped during a reveal keeps the first girl and is queued once.
- Fix: announceCard keeps the first pending girl, dedupes the queue and the hidden chip tap stays guarded.
- Fail-first: `captures/card-audit-pass60/fail-first.log` on clean base `67be96798`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `e0b598874`: `captures/card-audit-pass60/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `a69c6c710`; origin merge `e0b598874` keeping both sides of `5561ecbd3`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
