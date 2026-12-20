# Map audit pass 63 round 08 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round08.py`.
- **Area:** Two-door refusal proof saved.
- **Fault:** A refused pass while standing between two doors in one place had no proof.
- **Fix / change:** Run real TravelDoors on one door to refusal and save `two-door-refusal-proof.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
