# Map audit pass 60 round 04 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round04.py`.
- **Area:** TravelDoors fast retry no double play.
- **Fault:** A fast second trigger could play the pass sound twice.
- **Fix / change:** Trigger the same door again inside the cooldown and assert plays stays 1 and PassSoundPlays stays 1.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
