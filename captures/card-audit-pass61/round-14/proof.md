# Card audit pass 61 round 14 (TEST ONLY)

- Test: `scripts/test/test_card_pass61_round14.py`
- Fault: all three card tap handlers block both active drags and release cooldown.
- Fix: All three card handlers check touchDragMoved then touchDragCooldown before any tap path.
- Fail-first: `captures/card-audit-pass61/fail-first.log` on clean base `4c9e1435b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `b7c36906c`: `captures/card-audit-pass61/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `1c3d92afa`; origin merge `b7c36906c` keeping both sides of `d9f534ebd`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
