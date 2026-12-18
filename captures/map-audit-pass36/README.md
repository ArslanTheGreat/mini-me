# Map audit pass 36 proofs (TEST ONLY)

Pass 36 is 20 fresh map-side rounds on current main after pass 35 closed and world pass 17 closed. Scope: map-side gates, route scan, claim, cutting house, wallet, Gemkin pools/guidebook, grade label and R6 rig helpers. Every round fails first, then a small input guard lands in BETA and the matching byte-identical map copy.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected Pickaxe.luau, movement, mine interior/seams/mouth/light and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests`, `FAILED (failures=20)`).
- Focused pass 36: `focused-pass36.log` (`Ran 20 tests`, `OK`).
- Old pins: `test_map_pass35_round1..20` + `test_world_pass13_round13` + `test_world_pass14_round15` + `test_map_pass29_round6` → 23 tests OK.
- Wider old-module reference run: `old-map-tests.log` (244 tests, 122 skipped; 6 pre-existing baseline failures outside this change: 3 `test_module_contract`, 2 `test_first_two_minutes_audit`, 1 `test_map_pass3_round14` Luau shim verified failing on HEAD source).
