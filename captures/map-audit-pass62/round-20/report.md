# Map audit pass 62 round 20 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round20.py`.
- **Area:** ZoneSoundscape reuses one folder and stop cleans all beds.
- **Fault:** ZoneSoundscape must make one folder and stop must stop and destroy all beds without leaving travel mute set.
- **Fix / change:** Source check one folder creation, stop_all_beds in stop, and five-trip proof no leaks.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
