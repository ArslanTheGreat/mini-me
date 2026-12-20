# Map audit pass 68 round 08 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass68_round08.py`.
- **Area:** Target 2 suite comparison same counts no flaky test.
- **Fault:** Pass 68 target check could fail.
- **Fix / change:** suite-twice-compare.log has RUN1_RAN=2081, RUN2_RAN=2081, RUN1_SKIPPED=825, RUN2_SKIPPED=825, SUITE_TWICE_SAME=1, FLAKY_TEST=none.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs, doc, rounds and ledger (`captures/map-audit-pass68/fail-first.log`: `Ran 20 tests in 0.007s FAILED (failures=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; `captures/map-audit-pass68` proof logs.
- **Commit:** `62b7b4726`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
