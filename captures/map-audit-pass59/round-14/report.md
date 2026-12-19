# Map audit pass 59 round 14 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round14.py`.
- **Area:** Wildlife update sync before zone branch.
- **Fault:** The router position and range must sync after PivotTo before the pass 58 branch.
- **Fix / change:** Call state.sound:Sync(position, state.range) after PivotTo and before the pass 58 sound branch.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
