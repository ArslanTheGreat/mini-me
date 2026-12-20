# Map audit pass 64 round 07 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass64_round07.py`.
- **Area:** Failed destination with no retry options ends pass.
- **Fault:** TeleportInitFailed with no options left busy, trying state and cooldown stuck.
- **Fix / change:** Add a no-options branch that calls finish with a plain failure reason in both TravelDoors copies.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass64/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=4, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass64/`.
- **Commit:** `1c2737ef1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
