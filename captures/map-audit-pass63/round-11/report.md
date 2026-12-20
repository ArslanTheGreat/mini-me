# Map audit pass 63 round 11 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round11.py`.
- **Area:** ZoneSoundscape clears travel mute on refused state.
- **Fault:** on_travel_state must clear travelMuted and refresh on any non-travel state such as refused.
- **Fix / change:** Source check on_travel_state clears travelMuted and calls refresh in else branch; proof records refused state.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
