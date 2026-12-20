# Map audit pass 63 round 07 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round07.py`.
- **Area:** Flood edge proof keeps TravelDoors copies identical.
- **Fault:** Map and BETA TravelDoors must stay byte-identical with no mine block difference.
- **Fix / change:** Compare copies and check proof OK marker.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
