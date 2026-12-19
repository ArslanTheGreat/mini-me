# Card audit pass 63 round 15 (TEST ONLY)

- Test: `scripts/test/test_card_pass63_round15.py`
- Fault: Starter single source. Roster.STARTER = mica and g.starter mirror GirlCards local STARTER mica; mica row is Mica Vale, Verdant, Rough.
- Fix: Roster.STARTER = mica and g.starter mirror GirlCards local STARTER mica; mica row is Mica Vale, Verdant, Rough.
- Fail-first: `captures/card-audit-pass63/fail-first.log` on clean base `d5958bc72`: `Ran 20 tests FAILED (failures=19, errors=1)`.
- Focused after fix: `captures/card-audit-pass63/focused.log`: `Ran 20 tests OK`.
- Real proof: `captures/card-audit-pass63/real-proof.log`: REAL PROOF OK.
- Commit: `4b2375b14`; origin/main `8dce1e2d6` merged in `0e6798763`, then origin/main `e81b33ed3` merged in `c953bb9f1`; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
