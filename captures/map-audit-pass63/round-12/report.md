# Map audit pass 63 round 12 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round12.py`.
- **Area:** Bed after refused pass proof saved.
- **Fault:** The zone bed after a refused pass had no proof of one clean bed at right volume.
- **Fix / change:** Run real ZoneSoundscape trying then refused and save `bed-refusal-proof.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
