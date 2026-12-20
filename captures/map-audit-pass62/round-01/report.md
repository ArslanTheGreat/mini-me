# Map audit pass 62 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round01.py`.
- **Area:** Death mid-travel proof saved.
- **Fault:** Death in the middle of a travel had no headless proof.
- **Fix / change:** Run real TravelDoors with a mid-travel death and respawn; save `traveldoors-death-proof.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
