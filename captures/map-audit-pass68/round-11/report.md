# Map audit pass 68 round 11 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass68_round11.py`.
- **Area:** Target 3 copies identical and protected HUD, pickaxe, tools untouched.
- **Fault:** Pass 68 target check could fail.
- **Fix / change:** Real proof logs NO_NEW_HUD_FILE=1 and PROTECTED_UNTOUCHED=1, TravelDoors and TravelDoorsClient map and BETA copies byte-identical.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs, doc, rounds and ledger (`captures/map-audit-pass68/fail-first.log`: `Ran 20 tests in 0.007s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass68` proof logs.
- **Commit:** `62b7b4726`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
