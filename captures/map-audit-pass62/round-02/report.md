# Map audit pass 62 round 02 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round02.py`.
- **Area:** Death clears pending pass and stale retry.
- **Fault:** A death mid-travel could leave a pending pass and a dead delayed retry behind.
- **Fix / change:** Fire CharacterRemoving during a queued retry; assert pending cue is dropped and the old retry later stays silent.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
