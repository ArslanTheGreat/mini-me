# Map audit pass 63 round 20 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round20.py`.
- **Area:** Combined real proof log shows all four targets.
- **Fault:** The combined real proof log must hold all four target proof OK markers.
- **Fix / change:** Assert real-proof.log has all four PASS63 OK markers and death/two door markers.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
