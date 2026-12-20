# Map audit pass 60 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round01.py`.
- **Area:** TravelDoors headless proof saved under captures.
- **Fault:** The pass 59 gap had no full TravelDoors headless run.
- **Fix / change:** Load real `TravelDoors.luau` with real `Config.Warp` data and save `traveldoors-headless-proof.log` under captures.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
