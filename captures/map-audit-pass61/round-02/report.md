# Map audit pass 61 round 02 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round02.py`.
- **Area:** Hollow Lanterns real layout and cooldown 8.
- **Fault:** Hollow Lanterns doors were not proven with real Config.Warp values and 8 second cooldown.
- **Fix / change:** Run real Hollow Lanterns place, build two doors, read real Config.Warp cooldown 8 and prove blocked cooldown retries.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
