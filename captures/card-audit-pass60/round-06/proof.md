# Card audit pass 60 round 06 (TEST ONLY)

- Test: `scripts/test/test_card_pass60_round06.py`
- Fault: refreshFilterStyles reapplies tier and family selected chip styles.
- Fix: Added refreshFilterStyles with selected tier stone rim, bold, fill and tier mark and selected family paper rim, bold, fill and filter mark.
- Fail-first: `captures/card-audit-pass60/fail-first.log` on clean base `67be96798`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `e0b598874`: `captures/card-audit-pass60/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `a69c6c710`; origin merge `e0b598874` keeping both sides of `5561ecbd3`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
