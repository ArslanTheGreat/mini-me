# Map audit pass 64 round 09 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass64_round09.py`.
- **Area:** No stuck travel and next door works at once.
- **Fault:** A failed destination must not leave busy, trying state or cooldown blocking the next door.
- **Fix / change:** Press the other door at the same clock; proof one travel and one cue.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs and source edits (`captures/map-audit-pass64/fail-first.log`: `Ran 20 tests in 0.006s FAILED (failures=4, errors=15)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass64/`.
- **Commit:** `1c2737ef1`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
