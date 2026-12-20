# Map audit pass 66 round 18 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass66_round18.py`.
- **Area:** Doc target 3 leave cancel.
- **Fault:** Target 3 needs leaving cancel and no stale record.
- **Fix / change:** Doc records leaving door or zone cancels task and clears stale Wait N.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs and doc (`captures/map-audit-pass66/fail-first.log`: `Ran 20 tests in 0.007s FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass66/`.
- **Commit:** `92a5f96ae`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
