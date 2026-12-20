# Map audit pass 61 round 12 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round12.py`.
- **Area:** Pending pass sound is per player and cleared.
- **Fault:** Pending pass sound must be keyed by player and cleared on finish or leave.
- **Fix / change:** Check pendingPass[player] in finish and PlayerRemoving and in per-player travel.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
