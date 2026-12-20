# Map audit pass 65 round 07 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass65_round07.py`.
- **Area:** Cancel wait on finish, reset and leave.
- **Fault:** Leaving, dying or finishing must stop the wait countdown task.
- **Fix / change:** Add cancelWait and call in finish, resetTravel and PlayerRemoving in both copies.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass65/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass65/`.
- **Commit:** `25ebd93d1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
