# Map audit pass 41 proofs (TEST ONLY)

Pass 41 is 20 fresh TEST ONLY non-mine map fixes on main `6a1a74258`. Passes 21 to 40 were already used on main, so pass 41 is the next free number. It was claimed 2026-12-18 19:35 CST before source edits. Scope is small non-mine BETA map geometry and dress only: `RusticLook`, `RusticForms`, `RusticFinish`, `VaultDress` (deep hall) and `Clutter` outside the mine. Every round fails first, then a small fix lands in BETA and the matching byte-identical map copy.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected Pickaxe.luau, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests in 0.008s`, `FAILED (failures=20)`).
- Focused pass 41: `focused-pass41.log` (`Ran 20 tests in 0.003s`, `OK`).
- Affected pins: `affected-pins.log` (`Ran 348 tests in 0.133s`, `FAILED (failures=2, skipped=86)`); both failures are the pre-existing outside-lane card pin `test_walkaround_run4` on `GirlCompanions.luau`. Stale own pins `test_world_pass19_round07` and `test_world_pass21_round16` were updated for the new mossPatch yaw signature and separate folder guard.
- Map suite: `map-suite.log` (`Ran 1532 tests in 0.494s`, `FAILED (failures=8, errors=1, skipped=871)`); all 8 failures and 1 error are pre-existing outside-lane pins in `DeepWell`, `People` and `Wallet` (map passes 2, 4, 19, 32, 35).
- Fix/tests commit `9e19daca7`; 20 focused tests `scripts/test/test_map_pass41_round1..20.py`.
- Proof per round: `round-01..20/` (`report.md`, `evidence.json`, `checks.log`).
