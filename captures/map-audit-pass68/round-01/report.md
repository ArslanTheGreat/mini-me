# Map audit pass 68 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass68_round01.py`.
- **Area:** Target 1 one scripted ordered end-to-end proof holds PASS68 END TO END PROOF OK.
- **Fault:** Pass 68 target check could fail.
- **Fix / change:** One scripted run loads real TravelDoors twice and ZoneSoundscape once, logs END_TO_END_ONE_RUN=1 and STEP_SPAWN=1.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs, doc, rounds and ledger (`captures/map-audit-pass68/fail-first.log`: `Ran 20 tests in 0.007s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass68` proof logs.
- **Commit:** `62b7b4726`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
