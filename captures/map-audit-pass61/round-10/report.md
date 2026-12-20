# Map audit pass 61 round 10 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round10.py`.
- **Area:** Per-player cooldown and no shared block.
- **Fault:** One player cooldown must not block another player on the same door.
- **Fix / change:** Player A travels; player B triggers inside A cooldown and must travel; A retry stays blocked.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
