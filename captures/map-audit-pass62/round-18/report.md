# Map audit pass 62 round 18 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round18.py`.
- **Area:** No extra folders after five return trips.
- **Fault:** Five return trips must leave one audio folder and no extra folders.
- **Fix / change:** Assert EXTRA FOLDERS: 0, folders=1, bedsInFolder=1 and each trip one bed per zone.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
