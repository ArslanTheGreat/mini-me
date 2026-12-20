# Map audit pass 63 round 06 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round06.py`.
- **Area:** Edge probes record blocked, accepted, blocked.
- **Fault:** The three exact edge probes 7.99, 8.00 and 8.01 must all be recorded.
- **Fix / change:** Assert the three PROBE markers and one travel cue pair.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
