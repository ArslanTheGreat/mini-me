# Card audit pass 58 round 16 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round16.py`
- Fault: A new reveal clears an expired pending front first.
- Fix: announceCard clears an expired pending girl and stamp before claiming the chip, so a fresh reveal is not stuck behind dead data.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
