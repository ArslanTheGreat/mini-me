# Card audit pass 59 round 01 (TEST ONLY)

- Test: `scripts/test/test_card_pass59_round01.py`
- Fault: A duplicate find returns before the award and keeps one persist per real find.
- Fix: The duplicate guard stayed first in Cards.meet; awardFirstFind now runs once after the guard and before push/persist.
- Fail-first: `captures/card-audit-pass59/fail-first.log` on clean base `71900b852`: `Ran 20 tests FAILED (failures=16, errors=4)`.
- Focused after fix and after origin merge `aa5f60d32`: `captures/card-audit-pass59/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `d608a117b`; origin merge `aa5f60d32` keeping both sides of `3cf6e494d`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
