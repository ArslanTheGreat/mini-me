# Map audit pass 63 round 15 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round15.py`.
- **Area:** Bed restore uses stop_all_beds and map-only ZoneSoundscape.
- **Fault:** ZoneSoundscape must stop all beds and clear travel mute, and has no BETA copy.
- **Fix / change:** Source check stop_all_beds, map-only file, and proof one clean bed.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
