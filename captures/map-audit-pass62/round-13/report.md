# Map audit pass 62 round 13 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round13.py`.
- **Area:** New place starts its own bed once.
- **Fault:** After travel the new place must start its own zone bed once.
- **Fix / change:** Assert new street bed plays once, one folder, old cinder beds not playing; source refresh guard travelMuted.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
