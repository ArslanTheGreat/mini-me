# Map audit pass 62 round 03 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass62_round03.py`.
- **Area:** Respawn door works first try.
- **Fault:** After a mid-travel respawn the door could stay busy or keep the old cooldown.
- **Fix / change:** Fire CharacterAdded, press the door immediately and assert one accepted travel and one sound.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass62/fail-first.log`: `FAILED (errors=20)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass62/`.
- **Commit:** `1c3100dc6`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
