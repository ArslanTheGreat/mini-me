# Map audit pass 66 round 10 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass66_round10.py`.
- **Area:** Two-door retarget source.
- **Fault:** Other door press did not replace wait for pressed door.
- **Fix / change:** Track waitDoor and BETA_TravelNoteDoor, replace line on other door and keep one task.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs and doc (`captures/map-audit-pass66/fail-first.log`: `Ran 20 tests in 0.007s FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass66/`.
- **Commit:** `92a5f96ae`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
