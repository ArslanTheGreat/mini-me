# Map audit pass 62 round 05 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round05.py`.
- **Area:** Death proof shows old retry does not sound or block.
- **Fault:** The delayed retry from before death must not travel or play after respawn.
- **Fix / change:** Assert old retry callback result shows staleRetryTravels=0 and staleRetrySounds=0 and copies identical.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
