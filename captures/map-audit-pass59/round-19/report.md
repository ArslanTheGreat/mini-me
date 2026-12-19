# Map audit pass 59 round 19 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round19.py`.
- **Area:** ZoneSoundscape one bed per name at spawn.
- **Fault:** A respawn or old folder could keep a duplicate bed child.
- **Fix / change:** Add duplicate child cleanup in ensure_bed and run the spawn respawn proof with duplicateBeds=0 and streetPlaying=1.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
