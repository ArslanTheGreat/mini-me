# Map audit pass 63 round 13 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round13.py`.
- **Area:** Exactly one bed returns at right volume.
- **Fault:** After refusal one bed must return at volume 0.200 and play once.
- **Fix / change:** Assert activeBeds=1, bedPlaysDelta=1, volume=0.200, folderCount=1.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
