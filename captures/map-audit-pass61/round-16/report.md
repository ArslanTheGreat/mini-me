# Map audit pass 61 round 16 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round16.py`.
- **Area:** ToolOwn never loses a tool on travel.
- **Fault:** Tool ownership must not delete tools and must restore default tools on the new server.
- **Fix / change:** Source check ToolOwn retires duplicates, keeps DEFAULT_TOOLS and TravelDoors saves before TeleportAsync.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
