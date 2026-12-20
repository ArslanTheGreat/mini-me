# Map audit pass 62 round 19 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round19.py`.
- **Area:** Each trip stops old bed and starts new bed once.
- **Fault:** Every trip must stop the old place bed and start the new place bed once.
- **Fix / change:** Assert TRIPS_OLD_STOPPED=5, TRIPS_NEW_ONCE=5 and old bed stopped before teleport each leg.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
