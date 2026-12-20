# Map audit pass 68 round 10 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass68_round10.py`.
- **Area:** Target 3 lane copy pairs listed same, BETA mine block, or map only.
- **Fault:** Pass 68 target check could fail.
- **Fix / change:** copy-pairs.log lists TravelDoors and TravelDoorsClient SAME, AreaLight RusticLook Clutter BETA_MINE_BLOCK, ZoneSoundscape Wildlife RideClient MAP_ONLY with PASS68 COPY PAIRS OK.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs, doc, rounds and ledger (`captures/map-audit-pass68/fail-first.log`: `Ran 20 tests in 0.007s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass68` proof logs.
- **Commit:** `62b7b4726`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
