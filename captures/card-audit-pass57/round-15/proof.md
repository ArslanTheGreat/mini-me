# Card audit pass 57 round 15 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round15.py`
- Fault: Cold boot verifies remote classes.
- Fix: waitForRemotes checked child names only. It now requires State/SetParty RemoteFunction and Changed/Reveal RemoteEvent via functionOk/eventOk before returning the folder.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
