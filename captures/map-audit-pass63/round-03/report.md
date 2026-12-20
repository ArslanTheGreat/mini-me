# Map audit pass 63 round 03 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round03.py`.
- **Area:** Exactly one travel and one cue at the edge.
- **Fault:** The edge must give one accepted travel and one cue, and block at 8.01 s.
- **Fix / change:** Assert accepted travel at 108.00, blocked at 108.01, ACCEPTED_TRAVELS=1 and CUES=1.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
