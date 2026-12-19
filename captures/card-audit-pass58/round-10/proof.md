# Card audit pass 58 round 10 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round10.py`
- Fault: Roster computes the six family counts from the 43 rows.
- Fix: Added Roster.familyCounts initialized from Roster.families and incremented per row: Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
