# Map audit pass 63 round 17 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round17.py`.
- **Area:** Respawn standing bed comes back once at right volume.
- **Fault:** After death during mute the standing bed must return once at volume 0.200.
- **Fix / change:** Assert RESPAWN_BED_ONCE, respawnBedPlays=1, respawnActiveBeds=1, respawnVolume=0.200, mutedDuringDeath=1.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
