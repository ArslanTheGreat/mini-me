# Map audit pass 61 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round01.py`.
- **Area:** Other-doors proof saved for both places.
- **Fault:** Pass 60 proved only Wellmouth; Hollow Lanterns and Lost Meridian doors had no real headless run.
- **Fix / change:** Load real `TravelDoors.luau` with each real place id and save `traveldoors-other-doors-proof.log` under captures.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
