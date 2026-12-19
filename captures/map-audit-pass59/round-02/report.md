# Map audit pass 59 round 02 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round02.py`.
- **Area:** Wildlife proof in range, out of range and arrival.
- **Fault:** The proof shows one in-range play, zero out-of-range plays and one clean arrival play.
- **Fix / change:** Load the real Wildlife module and print the three counters from the mocked PlayerGui sounds.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
