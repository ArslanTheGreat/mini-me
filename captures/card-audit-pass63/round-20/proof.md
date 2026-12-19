# Card audit pass 63 round 20 (TEST ONLY)

- Test: `scripts/test/test_card_pass63_round20.py`
- Fault: Mirrors style and report. BETA/map CardArt and Roster pairs byte-identical; style rules and complete audit report stay intact.
- Fix: BETA/map CardArt and Roster pairs byte-identical; style rules and complete audit report stay intact.
- Fail-first: `captures/card-audit-pass63/fail-first.log` on clean base `d5958bc72`: `Ran 20 tests FAILED (failures=19, errors=1)`.
- Focused after fix: `captures/card-audit-pass63/focused.log`: `Ran 20 tests OK`.
- Real proof: `captures/card-audit-pass63/real-proof.log`: REAL PROOF OK.
- Commit: `4b2375b14`; origin/main `8dce1e2d6` merged in `0e6798763`, then origin/main `e81b33ed3` merged in `c953bb9f1`; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
