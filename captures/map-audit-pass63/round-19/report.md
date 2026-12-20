# Map audit pass 63 round 19 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round19.py`.
- **Area:** Death reset and ZoneSoundscape unmute source stay intact.
- **Fault:** TravelDoors must reset state to idle on death and respawn; ZoneSoundscape must clear mute and refresh after hold.
- **Fix / change:** Source check resetTravel, CharacterRemoving/CharacterAdded, first-arrival hold, on_travel_state; copies identical.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
