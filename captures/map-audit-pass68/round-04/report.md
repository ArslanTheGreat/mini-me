# Map audit pass 68 round 04 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass68_round04.py`.
- **Area:** Target 1 exact cinder and submerged border one bed set only.
- **Fault:** Pass 68 target check could fail.
- **Fix / change:** Real ZoneSoundscape at base plus CINDER_RADIUS 220 resolves cinder only, wind drip rumble playing, ocean sonar indoor off.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs, doc, rounds and ledger (`captures/map-audit-pass68/fail-first.log`: `Ran 20 tests in 0.007s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass68` proof logs.
- **Commit:** `62b7b4726`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
