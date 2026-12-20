# Map audit pass 67 round 15 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass67_round15.py`.
- **Area:** Target 4 zone bed muted for whole wait.
- **Fault:** Pass 67 target check could fail.
- **Fix / change:** Real ZoneSoundscape proof loads real module and checks street bed stopped at volume zero.
- **Failing first:** the 20-round baseline run failed all 20 tests before source fixes, proof logs and doc (`captures/map-audit-pass67/fail-first.log`: `Ran 20 tests in 0.004s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass67/real-proof.log`.
- **Commit:** `a71626eb0`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
