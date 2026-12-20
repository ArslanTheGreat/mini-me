# Map audit pass 63 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round01.py`.
- **Area:** Flood cooldown edge proof saved.
- **Fault:** The Flooded wait against the 8 s cooldown at 7.99, 8.00 and 8.01 s had no exact-edge proof.
- **Fix / change:** Run real TravelDoors with Flooded failure at 100.01 s and save `flood-edge-proof.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
