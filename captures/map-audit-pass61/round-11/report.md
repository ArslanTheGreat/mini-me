# Map audit pass 61 round 11 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round11.py`.
- **Area:** TravelDoors cooldown state is per player.
- **Fault:** Cooldown and busy state must be keyed by player, not shared globally.
- **Fix / change:** Source check lastTry, busy and tokens are keyed by player and cooldown check reads lastTry[player].
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
