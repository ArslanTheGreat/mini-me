# Map audit pass 65 round 04 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass65_round04.py`.
- **Area:** Wait countdown ticks once a second and stops.
- **Fault:** Countdown must not send Wait 0 or keep running past cooldown end.
- **Fix / change:** Tick every second, clamp 1..cooldown, clear note and stop at left <= 0, skip duplicate N.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass65/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass65/`.
- **Commit:** `25ebd93d1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
