# Map audit pass 62 round 10 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round10.py`.
- **Area:** TravelDoors retry source keeps 1 s retry and 8 s flood cap.
- **Fault:** The retry delay and Flooded cap must stay in both TravelDoors copies.
- **Fix / change:** Source check retryDelay 1, cooldown 8 from Config, floodDelay 15 clamped by math.min to cooldown, and both copies identical.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
