# Card audit pass 61 round 08 (TEST ONLY)

- Test: `scripts/test/test_card_pass61_round08.py`
- Fault: each rank cell keeps the 69 px label minimum and 44 px thumb height.
- Fix: Added FILTER_LABEL_MIN_W = 69 and the minimum tierCellW guard before tierRows.
- Fail-first: `captures/card-audit-pass61/fail-first.log` on clean base `4c9e1435b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `b7c36906c`: `captures/card-audit-pass61/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `1c3d92afa`; origin merge `b7c36906c` keeping both sides of `d9f534ebd`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
