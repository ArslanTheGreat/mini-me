# Map audit pass 65 round 17 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass65_round17.py`.
- **Area:** Doc target 2 countdown and proof.
- **Fault:** Target 2 needs countdown sequence and stop record.
- **Fix / change:** Doc records 8..1, no Wait 0, one update a second and PASS65 WAIT LINE PROOF OK.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass65/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass65/`.
- **Commit:** `25ebd93d1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
