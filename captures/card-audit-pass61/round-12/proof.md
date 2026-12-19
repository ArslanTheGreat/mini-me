# Card audit pass 61 round 12 (TEST ONLY)

- Test: `scripts/test/test_card_pass61_round12.py`
- Fault: a second finger during a drag cannot reset the drag start or moved flag.
- Fix: InputBegan only starts tracking when touchDragStart is nil, so a second finger cannot reset the drag.
- Fail-first: `captures/card-audit-pass61/fail-first.log` on clean base `4c9e1435b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `b7c36906c`: `captures/card-audit-pass61/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `1c3d92afa`; origin merge `b7c36906c` keeping both sides of `d9f534ebd`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
