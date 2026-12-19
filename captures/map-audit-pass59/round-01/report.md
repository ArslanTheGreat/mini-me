# Map audit pass 59 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round01.py`.
- **Area:** TEST ONLY proof saved under captures with real markers.
- **Fault:** Wildlife headless proof log is saved under pass 58 and pass 59 captures with both required real markers.
- **Fix / change:** Add the real Wildlife headless proof log under `captures/map-audit-pass58/` and `captures/map-audit-pass59/`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
