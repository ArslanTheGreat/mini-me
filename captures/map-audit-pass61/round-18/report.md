# Map audit pass 61 round 18 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round18.py`.
- **Area:** All 19 creature rows have real SoundAsset ids.
- **Fault:** Every real Wildlife creature row must point to a non-empty real cue SoundAsset id.
- **Fix / change:** Count 19 CREATURE rows, all six species counts 4 2 5 3 3 2, every row uses a real rbxasset id.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
