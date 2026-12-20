# Map audit pass 68 round 03 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass68_round03.py`.
- **Area:** Target 1 come back one cue, bench indoor bed and street bed off.
- **Fault:** Pass 68 target check could fail.
- **Fix / change:** Real return door to Wellmouth with one cue, Cutting House bench resolves indoor at 0.06 and street bed off.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs, doc, rounds and ledger (`captures/map-audit-pass68/fail-first.log`: `Ran 20 tests in 0.007s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass68` proof logs.
- **Commit:** `62b7b4726`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
