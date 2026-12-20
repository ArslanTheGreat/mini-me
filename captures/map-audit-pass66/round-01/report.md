# Map audit pass 66 round 01 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass66_round01.py`.
- **Area:** Phone wait line source uses one scaled line.
- **Fault:** Wait line could wrap or clip at 280 px.
- **Fix / change:** Set label TextWrapped false, TextScaled true, TextTruncate None in showLine on both client copies.
- **Failing first:** the 20-round baseline run failed all 20 tests before proof logs and doc (`captures/map-audit-pass66/fail-first.log`: `Ran 20 tests in 0.007s FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass66/`.
- **Commit:** `92a5f96ae`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
