# Map audit pass 65 round 13 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass65_round13.py`.
- **Area:** Arrival hold first press at end once.
- **Fault:** At hold end the first press must work once with one cue.
- **Fix / change:** Proof many presses inside hold queued zero, first press at 1.5 s gave one travel and one cue.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass65/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=7, errors=13)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass65/`.
- **Commit:** `25ebd93d1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
