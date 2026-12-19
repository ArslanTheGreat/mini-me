# Map audit pass 59 round 07 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass59_round07.py`.
- **Area:** Wildlife PlayerGui listener folder.
- **Fault:** No per-listener folder existed and the cue was parented to the creature body.
- **Fix / change:** Add `listener_folder(player)` using `player:FindFirstChild("PlayerGui")`, one Folder per listener; build_one uses the router.
- **Failing first:** the 20-round baseline run failed all 20 tests before the source edits and proof logs (`captures/map-audit-pass59/fail-first.log`: `FAILED (failures=8, errors=12)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass59/`; pass 58 Wildlife proof under `captures/map-audit-pass58/wildlife-headless-proof.log`.
- **Commit:** `6b6ad54f2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
