# Map audit pass 59 round 20 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round20.py`.
- **Area:** Respawn clean effect set and pass 58 hooks.
- **Fault:** Respawn effects in PartyTrail and CharacterIK must clear before rebuild; pass 58 hooks must stay.
- **Fix / change:** Check teardown/clear before rebuild, pass 58 respawn hooks and the respawn proof marker.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
