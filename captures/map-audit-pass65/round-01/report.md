# Map audit pass 65 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass65_round01.py`.
- **Area:** Server wait line in cooldown branch.
- **Fault:** A blocked door press during the cooldown showed nothing.
- **Fix / change:** Call existing say path with Wait %d more seconds... in the cooldown branch of both TravelDoors copies.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass65/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass65/`.
- **Commit:** `25ebd93d1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
