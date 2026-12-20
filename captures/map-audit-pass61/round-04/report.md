# Map audit pass 61 round 04 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round04.py`.
- **Area:** Cooldown blocks double travel before 8 seconds.
- **Fault:** A retry inside the 8 second cooldown could double travel or double play.
- **Fix / change:** Trigger again at once and at 7.9 s; assert teleport calls and plays stay 1; source keeps per-player cooldown guard.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
