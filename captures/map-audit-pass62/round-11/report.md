# Map audit pass 62 round 11 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round11.py`.
- **Area:** Zone bed travel proof saved.
- **Fault:** Travelling while the zone bed is loud had no headless proof.
- **Fix / change:** Run real ZoneSoundscape with travel state and save `zone-bed-travel-proof.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
