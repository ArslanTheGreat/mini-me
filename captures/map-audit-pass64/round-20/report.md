# Map audit pass 64 round 20 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass64_round20.py`.
- **Area:** Respawn does not replay cue and combined proof complete.
- **Fault:** Respawn must not replay arrival cue; combined proof must hold all four targets.
- **Fix / change:** Proof respawn cue still 1 and real-proof.log has all target markers.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass64/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=4, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass64/`.
- **Commit:** `1c2737ef1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
