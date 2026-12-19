# Card audit pass 59 round 15 (TEST ONLY)

- Test: `scripts/test/test_card_pass59_round15.py`
- Fault: A legacy saved party keeps only met roster ids and falls back to mica.
- Fix: The exact pass 58 party condition is kept after parseSavedParty maps legacy ids; unowned, unknown and duplicate ids drop and empty falls back to mica.
- Fail-first: `captures/card-audit-pass59/fail-first.log` on clean base `71900b852`: `Ran 20 tests FAILED (failures=16, errors=4)`.
- Focused after fix and after origin merge `aa5f60d32`: `captures/card-audit-pass59/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `d608a117b`; origin merge `aa5f60d32` keeping both sides of `3cf6e494d`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
