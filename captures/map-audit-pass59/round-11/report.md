# Map audit pass 59 round 11 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round11.py`.
- **Area:** Wildlife Stop and Sync per listener.
- **Fault:** Stop must stop every listener and Sync must stop a listener that leaves the zone.
- **Fix / change:** Add router:Stop over active sounds and router:Sync(position, range) stopping listeners now outside range.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
