# Map audit pass 60 round 12 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round12.py`.
- **Area:** Missing SoundAsset cue proof at most one warning.
- **Fault:** No proof showed a missing SoundAsset id skipping with one warning.
- **Fix / change:** Run the real Wildlife module with one missing cue id and count warnings, skipped cue and other cues.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
