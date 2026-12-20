# Map audit pass 61 round 05 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round05.py`.
- **Area:** Sound only on a real accepted pass.
- **Fault:** The pass cue played before TeleportAsync accepted, so a refused attempt still made a sound.
- **Fix / change:** Defer pass cue per player and play it only in attempt success; prove refused pass has no sound and retry success plays once.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
