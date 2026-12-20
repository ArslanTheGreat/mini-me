# Map audit pass 60 round 14 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round14.py`.
- **Area:** Missing SoundAsset cue skip in build_one.
- **Fault:** build_one warned for every creature with a missing cue and did not validate cue id.
- **Fix / change:** Add cue id validation and warnedCues one-time warning in Wildlife build_one; sound stays nil.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
