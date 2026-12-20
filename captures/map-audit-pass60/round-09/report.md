# Map audit pass 60 round 09 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round09.py`.
- **Area:** Ten zone changes no folder or Sound leak.
- **Fault:** Old folders or duplicate Sounds could leak across zone changes.
- **Fix / change:** Assert one folder, one sound set per player and no duplicate names or old folders after ten changes.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
