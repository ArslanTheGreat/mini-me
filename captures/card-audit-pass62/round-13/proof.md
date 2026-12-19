# Card audit pass 62 round 13 (TEST ONLY)

- Test: `scripts/test/test_card_pass62_round13.py`
- Fault: B during a reveal toggles cardsOn but stays hidden until reveal closes.
- Fix: B during reveal toggles cardsOn, hides under overlay, RenderStepped enables after reveal.
- Fail-first: `captures/card-audit-pass62/fail-first.log` on clean base `b798906e9`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass62/focused.log`: `Ran 20 tests OK`.
- Commit: `5162ef7dd`; origin/main `b96ed8a66` merged keeping both sides in `f062d1ffd`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
