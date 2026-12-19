# Map audit pass 59 round 15 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round15.py`.
- **Area:** Wildlife pass 58 guards stay intact.
- **Fault:** The pass 58 in-zone, startle and timed guards must remain with the router.
- **Fix / change:** Keep the pass 58 branch text and add the proof marker check.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
