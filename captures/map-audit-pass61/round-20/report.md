# Map audit pass 61 round 20 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round20.py`.
- **Area:** Real Wildlife cue data keeps real ids and pass 60 proof.
- **Fault:** The real cue table and pass 60 Wildlife proof must still agree with the data report.
- **Fix / change:** Source check six species and real cue ids; pass 60 proof markers stay plus 19 report rows.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
