# Card audit pass 57 round 14 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round14.py`
- Fault: GirlCardRemotes folder parented after all five remotes.
- Fix: GirlCards.start parented the folder before creating remotes, so a cold client could see a partial folder. folder.Parent now runs after Changed exists.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
