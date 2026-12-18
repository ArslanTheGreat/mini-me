# Map audit pass 37 proofs (TEST ONLY)

Pass 37 is 20 fresh map-side rounds on current main after pass 36 closed. Scope: `GirlGear`, `Chibi`, `Hoverboard`, `Save`, `TravelDoors` and `CloseButton`. Every round fails first, then a small input guard lands in BETA and the matching byte-identical map copy.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected Pickaxe.luau, movement, mine interior/seams/mouth/light and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests`, `FAILED (failures=20)`).
- Focused pass 37: `focused-pass37.log` (`Ran 20 tests`, `OK`).
- Old map pass pins: `old-map-pins.log` (`Ran 1452 tests`, `FAILED (failures=63, skipped=805)`); all 63 failures are pre-existing on current main outside the six edited modules; no pass 37 failure.
- Fix commit `1140324d8`; 20 focused tests `scripts/test/test_map_pass37_round1..20.py`.
