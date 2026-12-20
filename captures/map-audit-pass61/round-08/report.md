# Map audit pass 61 round 08 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round08.py`.
- **Area:** Two players same door proof saved.
- **Fault:** Two players through one door at the same second had no headless proof.
- **Fix / change:** Run real TravelDoors and save `two-players-proof.log` under captures.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
