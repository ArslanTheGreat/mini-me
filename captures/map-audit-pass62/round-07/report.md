# Map audit pass 62 round 07 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round07.py`.
- **Area:** Accepted retry plays its cue once.
- **Fault:** A refused attempt plus accepted retry must play the pass cue only on the accepted retry.
- **Fix / change:** Assert refused sound 0, accepted retry sound plays 1 and total sound plays 1.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
