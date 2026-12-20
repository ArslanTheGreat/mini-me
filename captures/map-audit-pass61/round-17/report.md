# Map audit pass 61 round 17 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round17.py`.
- **Area:** Wildlife data report saved for 19 creatures.
- **Fault:** The 19 Wildlife creatures had no real SoundAsset data report.
- **Fix / change:** Run real SoundAssets and Wildlife data, list all 19 creatures and save `wildlife-data-report.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
