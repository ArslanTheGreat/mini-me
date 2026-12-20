# Map audit pass 60 round 05 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round05.py`.
- **Area:** TravelDoors disabled door stays silent.
- **Fault:** A disabled door prompt could still travel and play if an old Triggered callback fired.
- **Fix / change:** Guard travel on the door rift TravelPrompt Enabled state so a disabled door plays nothing.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
