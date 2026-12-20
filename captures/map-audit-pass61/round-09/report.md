# Map audit pass 61 round 09 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round09.py`.
- **Area:** Two players each get one travel and one sound.
- **Fault:** A shared sound or travel path could give a player two travels or none.
- **Fix / change:** Trigger two players back to back on one door and assert exactly two teleport calls and two sound plays.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
