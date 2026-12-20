# Map audit pass 67 round 14 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass67_round14.py`.
- **Area:** Target 4 wait line full cooldown while state asked.
- **Fault:** Pass 67 target check could fail.
- **Fix / change:** Real server and client proof shows Wait 8 to Wait 1 with state asked throughout.
- **Failing first:** the 20-round baseline run failed all 20 tests before source fixes, proof logs and doc (`captures/map-audit-pass67/fail-first.log`: `Ran 20 tests in 0.004s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass67/real-proof.log`.
- **Commit:** `a71626eb0`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
