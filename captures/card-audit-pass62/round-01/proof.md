# Card audit pass 62 round 01 (TEST ONLY)

- Test: `scripts/test/test_card_pass62_round01.py`
- Fault: all 43 names fit the 76 x 32 card name row at 280/320 px and NAME_FALLBACK/PHONE_MIN_W constants.
- Fix: Added NAME_FALLBACK=12, PHONE_MIN_W=280; all 43 names checked at 280 and 320 px.
- Fail-first: `captures/card-audit-pass62/fail-first.log` on clean base `b798906e9`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass62/focused.log`: `Ran 20 tests OK`.
- Commit: `5162ef7dd`; origin/main `b798906e9` fetched fresh and unchanged (0 ahead / 0 behind). TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
