# Map audit pass 62 round 15 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round15.py`.
- **Area:** ZoneSoundscape travel mute is map-only and resets on stop.
- **Fault:** ZoneSoundscape has no BETA copy; stop must clear travelMuted and all beds.
- **Fix / change:** Check map-only file and stop clears travelMuted and calls stop_all_beds before destroying beds.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
