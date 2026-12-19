# Card audit pass 62 round 15 (TEST ONLY)

- Test: `scripts/test/test_card_pass62_round15.py`
- Fault: locked face hides portrait art, token and rank colour and shows lock placeholders.
- Fix: Locked face hides hero, token and rank colour with lock placeholders only.
- Fail-first: `captures/card-audit-pass62/fail-first.log` on clean base `b798906e9`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass62/focused.log`: `Ran 20 tests OK`.
- Commit: `5162ef7dd`; origin/main `b96ed8a66` merged keeping both sides in `f062d1ffd`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
