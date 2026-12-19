# Card audit pass 62 round 10 (TEST ONLY)

- Test: `scripts/test/test_card_pass62_round10.py`
- Fault: B clears stale smoothed trail when turning cards back on.
- Fix: B handler clears smoothed when cardsOn becomes true so returned companion snaps to slot.
- Fail-first: `captures/card-audit-pass62/fail-first.log` on clean base `b798906e9`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass62/focused.log`: `Ran 20 tests OK`.
- Commit: `5162ef7dd`; origin/main `b798906e9` fetched fresh and unchanged (0 ahead / 0 behind). TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
