# Map audit pass 64 round 11 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass64_round11.py`.
- **Area:** Finish clears arrival hold and state.
- **Fault:** finish must clear arrivalHold, lastTry, state and show Cfg.message.
- **Fix / change:** Source check finish clears all travel slots and sets refused in both copies.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass64/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=4, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass64/`.
- **Commit:** `1c2737ef1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
