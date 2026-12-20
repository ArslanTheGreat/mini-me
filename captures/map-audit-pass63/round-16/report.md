# Map audit pass 63 round 16 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round16.py`.
- **Area:** Death during muted window proof saved.
- **Fault:** Death during the muted travel window had no proof of bed restore and first-press door.
- **Fix / change:** Run real ZoneSoundscape and TravelDoors death during mute and save `death-muted-proof.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
