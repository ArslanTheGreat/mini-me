# Map audit pass 62 round 09 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round09.py`.
- **Area:** Refusal does not lock out longer than cooldown and retry cue once.
- **Fault:** The refusal path must keep the lock no longer than the 8 s cooldown and play cue once on retry.
- **Fix / change:** Assert maxLock=8, LOCK NOT LONGER THAN 8, flood retry accepted and cue plays once across the pass and retry.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
