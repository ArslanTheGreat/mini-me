# Map audit pass 63 round 09 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass63_round09.py`.
- **Area:** Other door works straight away with one travel and cue.
- **Fault:** After door A refusal the other door must work at once with one accepted travel and one cue.
- **Fix / change:** Trigger door B immediately after refusal; assert one accepted travel and one cue and no cue on refused door.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass63/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass63/`.
- **Commit:** `903859526`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
