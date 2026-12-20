# Map audit pass 63 round 04 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round04.py`.
- **Area:** No double penalty after late Flooded failure.
- **Fault:** A Flooded failure at 100.01 s waited 8 s and retried at 108.01 s, past the 8 s cooldown.
- **Fix / change:** Clamp Flooded wait to remaining cooldown; assert wait 7.99 and retry due at 108.00, not 108.01.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
