# Map audit pass 60 round 15 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass60_round15.py`.
- **Area:** Player leaves mid-cue stops cue and cleans folder.
- **Fault:** Wildlife did not handle PlayerRemoving, so a leaving listener kept a Sound and folder.
- **Fix / change:** Add router:Leave(player) to stop and destroy that listener Sound and folder, and connect Players.PlayerRemoving once.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass60/fail-first.log`: `FAILED (failures=5, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass60/`.
- **Commit:** `9e47005fd`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
