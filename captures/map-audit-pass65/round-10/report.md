# Map audit pass 65 round 10 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass65_round10.py`.
- **Area:** Client showLine dedupe and clearLine helper.
- **Fault:** Repeated same text created repeated HG_TravelLine entries.
- **Fix / change:** Return early in showLine for same text; add clearLine to destroy existing line.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass65/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass65/`.
- **Commit:** `25ebd93d1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
