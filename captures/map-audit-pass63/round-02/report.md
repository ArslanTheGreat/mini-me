# Map audit pass 63 round 02 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round02.py`.
- **Area:** No early pass at 7.99 seconds.
- **Fault:** A retry before the full 8 s cooldown would pass early.
- **Fix / change:** At 107.99 s assert no accepted travel and manual press blocked; source keeps strict < cooldown guard.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
