# Map audit pass 40 proofs (TEST ONLY)

Pass 40 is 20 fresh map-side rounds on newest main `c5e69d42d` after pass 39 closed. It was claimed 2026-12-18 17:14 CST before source edits. Scope: `DeepGates`, `GemkinPools`, `Claim`, `CuttingHouse`, `TravelDoors`, `AreaLight`, `Chibi`, `GirlGear`, `RigPart`, `GemkinGuidebook`, `DayCycle` and `Save`. Every round fails first, then a small input guard lands in BETA and the matching byte-identical map copy. `VaultDress` and `Clutter` were left alone to avoid the world lane.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected Pickaxe.luau, movement, mine interior/seams/mouth/light and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests`, `FAILED (failures=20)`).
- Focused pass 40: `focused-pass40.log` (`Ran 20 tests`, `OK`).
- Old map pass pins: `old-map-pins.log` (`Ran 1512 tests`, `FAILED (failures=63, errors=1, skipped=805)`); all 63 failures and one stale DeepWell pin error are pre-existing on current main outside the twelve edited modules; no pass 40 failure.
- Fix/tests commit `2afb5a3d0`; 20 focused tests `scripts/test/test_map_pass40_round1..20.py`.
