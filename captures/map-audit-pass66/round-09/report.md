# Map audit pass 66 round 09 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass66_round09.py`.
- **Area:** Leaving door or teleport cancels clean.
- **Fault:** Door leave and teleport away must both cancel.
- **Fix / change:** Proof checks leave zone and teleport away clear note and stop task, no stale Wait N.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs and doc (`captures/map-audit-pass66/fail-first.log`: `Ran 20 tests in 0.007s FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass66/`.
- **Commit:** `92a5f96ae`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
