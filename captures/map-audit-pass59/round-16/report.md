# Map audit pass 59 round 16 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round16.py`.
- **Area:** Wildlife two players own zone proof.
- **Fault:** The proof must show each player hears only their own zone and the other zone never plays.
- **Fix / change:** Assert player C hears only the sky ray cue and player D hears only the pine stag cue; outside count zero.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
