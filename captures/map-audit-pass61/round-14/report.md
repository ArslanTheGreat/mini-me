# Map audit pass 61 round 14 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round14.py`.
- **Area:** Held tool and Backpack tool survive travel pass.
- **Fault:** Travel must not destroy or orphan the held tool or the other tool in Backpack.
- **Fix / change:** Assert Tool parent Character 1, Tool destroyed 0, Backpack tool survives 1 and carry attrs unchanged 1.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
