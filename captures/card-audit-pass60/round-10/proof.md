# Card audit pass 60 round 10 (TEST ONLY)

- Test: `scripts/test/test_card_pass60_round10.py`
- Fault: A chosen rank filter shows the real roster count and matching header count.
- Fix: Filtered count attributes and tier headers use the real roster tier counts Prism 2, Radiant 4, Lustrous 7, Polished 12, Rough 18.
- Fail-first: `captures/card-audit-pass60/fail-first.log` on clean base `67be96798`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `e0b598874`: `captures/card-audit-pass60/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `a69c6c710`; origin merge `e0b598874` keeping both sides of `5561ecbd3`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
