# Map audit pass 60 round 18 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round18.py`.
- **Area:** Player leaves cleanup removes active and folder.
- **Fault:** router:Leave must clear active entry, stop and destroy the Sound and destroy audio folders.
- **Fix / change:** Source check Leave stops, destroys sound, sets active nil and destroys folder.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
