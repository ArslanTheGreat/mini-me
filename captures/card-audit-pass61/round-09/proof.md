# Card audit pass 61 round 09 (TEST ONLY)

- Test: `scripts/test/test_card_pass61_round09.py`
- Fault: all five rank buttons stay apart and clear of the close pad on narrow phones.
- Fix: Rank cells are at least 69 x 44 px; rank row top 52 clears close pad bottom 41 on 280-430 px.
- Fail-first: `captures/card-audit-pass61/fail-first.log` on clean base `4c9e1435b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `b7c36906c`: `captures/card-audit-pass61/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `1c3d92afa`; origin merge `b7c36906c` keeping both sides of `d9f534ebd`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
