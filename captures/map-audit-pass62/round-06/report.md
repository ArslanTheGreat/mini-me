# Map audit pass 62 round 06 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round06.py`.
- **Area:** Refused pass retry proof saved.
- **Fault:** Refused pass and immediate retry had no dedicated headless proof.
- **Fix / change:** Run real TravelDoors refused pass then accepted retry; save `traveldoors-refusal-proof.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
