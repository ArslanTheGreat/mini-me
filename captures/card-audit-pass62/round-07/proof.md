# Card audit pass 62 round 07 (TEST ONLY)

- Test: `scripts/test/test_card_pass62_round07.py`
- Fault: rank filter switch and return to ALL redraws with fresh roster counts and no stale filter.
- Fix: Tier and family handlers redraw fresh counts on switch and back to ALL.
- Fail-first: `captures/card-audit-pass62/fail-first.log` on clean base `b798906e9`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass62/focused.log`: `Ran 20 tests OK`.
- Commit: `5162ef7dd`; origin/main `b798906e9` fetched fresh and unchanged (0 ahead / 0 behind). TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
