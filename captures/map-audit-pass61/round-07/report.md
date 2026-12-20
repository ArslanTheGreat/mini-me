# Map audit pass 61 round 07 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round07.py`.
- **Area:** Other doors rolloff edge range both places.
- **Fault:** Each other place must prove rolloff min 12 max 48 and edge gain 0.
- **Fix / change:** Assert two ROLLOFF EDGE OK markers with min=12 max=48 edge=0.000.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
