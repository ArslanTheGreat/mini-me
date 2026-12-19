# Card audit pass 60 round 08 (TEST ONLY)

- Test: `scripts/test/test_card_pass60_round08.py`
- Fault: openPage always resets the collection scroll to the top before drawing.
- Fix: openPage calls scrollTopForFilter before layoutFilters and drawPageNow.
- Fail-first: `captures/card-audit-pass60/fail-first.log` on clean base `67be96798`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `e0b598874`: `captures/card-audit-pass60/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `a69c6c710`; origin merge `e0b598874` keeping both sides of `5561ecbd3`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
