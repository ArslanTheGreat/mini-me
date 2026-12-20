# Map audit pass 63 round 10 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round10.py`.
- **Area:** TravelDoors refusal clears busy, cooldown, pending and travel state.
- **Fault:** finish must clear per-player travel state and set refused so the muted state clears.
- **Fix / change:** Source check finish clears busy, tries, pendingPass, lastTry and sets BETA_TravelState refused in both copies.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
