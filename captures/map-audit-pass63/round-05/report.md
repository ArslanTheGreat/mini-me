# Map audit pass 63 round 05 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round05.py`.
- **Area:** TravelDoors Flooded wait aligns to remaining cooldown in both copies.
- **Fault:** Flooded wait must use remaining cooldown and keep the pass 62 clamp.
- **Fix / change:** Source check both copies keep the 8 s clamp and add remaining-cooldown math.min with math.max(0, remaining).
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
