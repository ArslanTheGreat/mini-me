# Card audit pass 58 round 02 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round02.py`
- Fault: Duplicate, unknown and malformed state rows cannot add or remove page cards.
- Fix: State rows were trusted as-is. Canonical overlay uses byId[row.id] and g.met == true, drops unknown ids and ignores duplicates and malformed rows.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
