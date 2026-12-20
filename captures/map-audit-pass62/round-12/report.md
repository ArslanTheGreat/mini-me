# Map audit pass 62 round 12 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round12.py`.
- **Area:** Old zone bed stops on travel start.
- **Fault:** The loud old zone bed must stop before the teleport starts.
- **Fix / change:** Assert on BETA_TravelState trying all cinder beds stop and active zone clears; source listens and stops all beds.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
