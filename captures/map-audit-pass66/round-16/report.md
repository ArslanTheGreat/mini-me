# Map audit pass 66 round 16 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass66_round16.py`.
- **Area:** Doc target 1 phone fit.
- **Fault:** Target 1 needs 280 px and no wrap record.
- **Fix / change:** Doc records 280 px, no clipping, no wrap, Wait 8 and Wait 1.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs and doc (`captures/map-audit-pass66/fail-first.log`: `Ran 20 tests in 0.007s FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass66/`.
- **Commit:** `92a5f96ae`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
