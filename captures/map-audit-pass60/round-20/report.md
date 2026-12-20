# Map audit pass 60 round 20 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round20.py`.
- **Area:** Pass 59 Wildlife markers stay with pass 60 changes.
- **Fault:** Pass 59 proof, zone changes, missing cue and leave cleanup must all hold together.
- **Fix / change:** Combine pass 59 regression markers with pass 60 folder, missing cue and leave proof markers.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
