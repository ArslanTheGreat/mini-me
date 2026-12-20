# Map audit pass 63 round 14 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round14.py`.
- **Area:** Old bed is not left playing underneath.
- **Fault:** The old bed must stop at mute and not play underneath the returning bed.
- **Fix / change:** Assert oldPlaying=0 at mute, oldStops=1, duplicateStreetSounds=0 and OLD_NOT_UNDERNEATH.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
