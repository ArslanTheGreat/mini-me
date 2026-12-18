# Map audit pass 38 proofs (TEST ONLY)

Pass 38 is 20 fresh map-side rounds on current main after pass 37 closed. Scope: `GirlGear`, `Chibi`, `Save`, `TravelDoors`, `GemkinPools`, `MoodLight`, `BibleSweep`, `DayCycle`, `AreaLight` and `VaultDress`. Every round fails first, then a small input guard lands in BETA and the matching byte-identical map copy.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected Pickaxe.luau, movement, mine interior/seams/mouth/light and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests`, `FAILED (failures=20)`).
- Focused pass 38: `focused-pass38.log` (`Ran 20 tests`, `OK`).
- Old map pass pins: `old-map-pins.log` (`Ran 1472 tests`, `FAILED (failures=63, errors=1, skipped=805)`); all 63 failures and one stale DeepWell pin error are pre-existing on current main outside the ten edited modules; no pass 38 failure.
- Fix commit `588d2f3ec`; 20 focused tests `scripts/test/test_map_pass38_round1..20.py`.
