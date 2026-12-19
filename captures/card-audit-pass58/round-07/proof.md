# Card audit pass 58 round 07 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round07.py`
- Fault: Family chip resets scroll and Rough still spans nine rows.
- Fix: Family filter handler now resets scroll; Rough count is 18, nine two-column rows at 320 px.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
