# Map audit pass 65 round 05 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass65_round05.py`.
- **Area:** Wait sequence 8 to 1 then clear at 0.
- **Fault:** Wait N must count down correctly across the 8 second cooldown.
- **Fix / change:** Real proof records 8,7,6,5,4,3,2,1 and empty note at 8 s with no Wait 0.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass65/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass65/`.
- **Commit:** `25ebd93d1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
