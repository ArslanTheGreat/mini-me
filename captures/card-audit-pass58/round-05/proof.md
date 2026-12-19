# Card audit pass 58 round 05 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round05.py`
- Fault: Count label exposes RosterTotal and FoundCount attributes.
- Fix: Added RosterTotal = #Roster.all and FoundCount = metCount beside Complete so the counter matches the real 43 roster.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
