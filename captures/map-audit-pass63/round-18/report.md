# Map audit pass 63 round 18 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round18.py`.
- **Area:** Door works on first press after respawn with one cue.
- **Fault:** After death during mute the first door press must give one travel and one cue and old pending must not fire.
- **Fix / change:** Assert FIRST_PRESS_TRAVELS=1, FIRST_PRESS_CUES=1, doorFirstPress=1, staleSettleSilent=1, oldPendingCleared=1.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
