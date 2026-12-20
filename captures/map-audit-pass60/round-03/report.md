# Map audit pass 60 round 03 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round03.py`.
- **Area:** TravelDoors ride cue proof.
- **Fault:** No real run proved the riding pass cue.
- **Fix / change:** Trigger a second door prompt for a player with HG_Ride and assert ride cue id, speed and one play.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
