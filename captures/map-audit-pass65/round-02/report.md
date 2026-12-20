# Map audit pass 65 round 02 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass65_round02.py`.
- **Area:** Client note listener and HG_TravelLine reuse.
- **Fault:** Client did not listen to BETA_TravelNote changes.
- **Fix / change:** Add BETA_TravelNote listener that shows note in existing HG_TravelLine and clears on empty; copies identical.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass65/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass65/`.
- **Commit:** `25ebd93d1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
