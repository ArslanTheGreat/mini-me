# Map audit pass 62 round 17 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round17.py`.
- **Area:** No leaked sounds after five return trips.
- **Fault:** After five return trips no old bed sound may stay playing or leak.
- **Fix / change:** Assert leakedSounds=0, activeBedsAtEnd=1 and one clean bed in the standing place.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
