# Map audit pass 42 proofs (TEST ONLY)

Pass 42 is 20 fresh TEST ONLY non-mine map fixes on main `3ea5f0969`. Pass 41 is closed on main, so pass 42 is the next free number, claimed 2026-12-18 20:18 CST before source edits. Scope is small non-mine BETA map geometry and dress only: `RusticShapes`, `GreatTreeRoute`, `RusticLook` and `Clutter` outside the mine. Every round fails first, then a small fix lands in BETA and the matching byte-identical map copy.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests in 0.005s`, `FAILED (failures=20)`).
- Focused pass 42: `focused-pass42.log` (`Ran 20 tests in 0.003s`, `OK`).
- Affected pins: `affected-pins.log` (`Ran 377 tests in 1.267s`, `FAILED (failures=2, skipped=63)`); both failures are the pre-existing outside-lane card pin `test_walkaround_run4` on `GirlCompanions.luau`. Stale own pin `test_world_pass4_round18` was updated for the new hanging lantern height y + 5.14.
- Map suite: `map-suite.log` (`Ran 1552 tests in 0.496s`, `FAILED (failures=9, errors=1, skipped=871)`); all failures and the error are pre-existing outside-lane pins in `DeepWell`, `People`, `Wallet` and `GirlCompanions`.
- Fix/tests commit `67696f25b`; 20 focused tests `scripts/test/test_map_pass42_round01..20.py`.
- Proof per round: `round-01..20/` (`report.md`, `evidence.json`, `checks.log`).
