# Card audit pass 58 round 11 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round11.py`
- Fault: Family filter chips read Roster.familyCounts when present.
- Fix: makeFilter keeps its scan fallback and now prefers the validated Roster.familyCounts total for the chip label.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
