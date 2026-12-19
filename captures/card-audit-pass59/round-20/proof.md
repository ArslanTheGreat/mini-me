# Card audit pass 59 round 20 (TEST ONLY)

- Test: `scripts/test/test_card_pass59_round20.py`
- Fault: The six deep-mine plinths report the right girl name and rank letter.
- Fix: Checked the six deep plinths sable S, ines A, tamsin B, odile C, elska D and lyn D in Roster and the rank in FindTruth report.
- Fail-first: `captures/card-audit-pass59/fail-first.log` on clean base `71900b852`: `Ran 20 tests FAILED (failures=16, errors=4)`.
- Focused after fix and after origin merge `aa5f60d32`: `captures/card-audit-pass59/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `d608a117b`; origin merge `aa5f60d32` keeping both sides of `3cf6e494d`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
