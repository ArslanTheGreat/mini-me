# Map audit pass 61 round 15 (TEST ONLY)

- **Test:** `scripts/test/test_map_pass61_round15.py`.
- **Area:** PickaxeCarry teleport keeps stow and clears old state.
- **Fault:** Pickaxe carry must keep stow pose and tier key on teleport and clear old carry on reset.
- **Fix / change:** Source check teleport stowedBefore, keptTierKey, CharacterRemoving reset and CharacterAdded reset plus attach.
- **Failing first:** the 20-round baseline run failed all 20 tests before the proof logs (`captures/map-audit-pass61/fail-first.log`: `FAILED (failures=1, errors=19)`).
- **Passing check:** `checks.log` -> `Ran 1 test in 0.000s OK`.
- **Evidence:** `evidence.json`; proof logs under `captures/map-audit-pass61/`.
- **Commit:** `aa4a89df2`. TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish.
