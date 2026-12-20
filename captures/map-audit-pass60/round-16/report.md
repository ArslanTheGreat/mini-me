# Map audit pass 60 round 16 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round16.py`.
- **Area:** Player leaves mid-cue proof stops and cleans.
- **Fault:** No proof showed the leaving player Sound stopped and folder cleaned.
- **Fix / change:** Fire PlayerRemoving while the cue plays and assert stopped cue and destroyed folder.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
