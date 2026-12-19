# Card audit pass 61 round 01 (TEST ONLY)

- Test: `scripts/test/test_card_pass61_round01.py`
- Fault: one card tap at a time with a debounce and an in-flight lock.
- Fix: Added claimCardTap, releaseCardTap, CARD_TAP_DEBOUNCE, busy lock, debounce and token timeout.
- Fail-first: `captures/card-audit-pass61/fail-first.log` on clean base `4c9e1435b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `b7c36906c`: `captures/card-audit-pass61/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `1c3d92afa`; origin merge `b7c36906c` keeping both sides of `d9f534ebd`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
