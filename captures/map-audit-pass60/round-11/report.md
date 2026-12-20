# Map audit pass 60 round 11 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round11.py`.
- **Area:** Missing SoundAsset cue id skips quietly.
- **Fault:** A cue with a missing SoundAsset id could error or warn once per creature.
- **Fix / change:** Validate cue id before the router and keep a warnedCues set so one bad cue warns at most once.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
