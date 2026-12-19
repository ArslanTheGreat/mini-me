# Card audit pass 58 round 20 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round20.py`
- Fault: A saved party keeps only owned ids and falls back to starter.
- Fix: saved() now keeps only ids where Roster.byId[id] and c.met[id] == true; all-unowned saved parties fall back to mica through cleanPartyList.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
