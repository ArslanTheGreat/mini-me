# Map audit pass 62 round 14 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round14.py`.
- **Area:** Refused pass restores standing zone bed once.
- **Fault:** If the pass is refused while the bed is muted, the standing bed must come back once.
- **Fix / change:** Set travel state refused after trying and assert standing cinder beds restart once with no duplicate.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
