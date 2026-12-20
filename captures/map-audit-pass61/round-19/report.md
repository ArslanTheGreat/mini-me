# Map audit pass 61 round 19 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round19.py`.
- **Area:** List cues that would warn today as data report only.
- **Fault:** The report must name any cue that would warn today; none should be hidden.
- **Fix / change:** Assert warnCues=0 and CUES THAT WOULD WARN TODAY: none, and no data edit is claimed.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
