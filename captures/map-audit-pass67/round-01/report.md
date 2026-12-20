# Map audit pass 67 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass67_round01.py`.
- **Area:** Target 1 server wait end clears note, note door, wait door and restores idle.
- **Fault:** Pass 67 target check could fail.
- **Fix / change:** EndWaitRestore and wait tick source checks on both server copies.
- **Failing first:** the 20-round baseline run failed all 20 tests before source fixes, proof logs and doc (`captures/map-audit-pass67/fail-first.log`: `Ran 20 tests in 0.004s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass67/real-proof.log`.
- **Commit:** `a71626eb0`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
