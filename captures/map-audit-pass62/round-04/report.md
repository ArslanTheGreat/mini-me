# Map audit pass 62 round 04 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round04.py`.
- **Area:** TravelDoors resets all travel state on death and spawn.
- **Fault:** resetTravel must clear pendingPass, busy, tries, cooldown and bump the token.
- **Fix / change:** Source check resetTravel clears all slots, watchRespawn listens to CharacterRemoving and CharacterAdded, and start binds it once.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
