# Map audit pass 61 round 13 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round13.py`.
- **Area:** Tool and pickaxe carry travel proof saved.
- **Fault:** A player traveling with a held tool and pickaxe carry had no headless proof.
- **Fix / change:** Run real TravelDoors with a held Tool and pickaxe carry attributes and save `tool-carry-travel-proof.log`.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
