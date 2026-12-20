# Map audit pass 62 round 08 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round08.py`.
- **Area:** Flooded refusal wait not longer than 8 seconds.
- **Fault:** A Flooded refusal waited 15 s, longer than the 8 s cooldown.
- **Fix / change:** Fire TeleportInitFailed with Flooded and assert the scheduled retry wait is 8 (min of floodDelay 15 and cooldown 8).
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
