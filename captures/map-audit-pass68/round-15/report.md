# Map audit pass 68 round 15 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass68_round15.py`.
- **Area:** Target 4 sound summary covers ambient, zone bed, door cue, travel cue and arrival.
- **Fault:** Pass 68 target check could fail.
- **Fix / change:** Doc Arslan section names ambient, zone bed, door cue, travel cue and arrival.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs, doc, rounds and ledger (`captures/map-audit-pass68/fail-first.log`: `Ran 20 tests in 0.007s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass68` proof logs.
- **Commit:** `62b7b4726`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
