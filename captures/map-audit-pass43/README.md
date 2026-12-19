# Map audit pass 43 proofs (TEST ONLY)

Pass 43 is 20 fresh TEST ONLY non-mine map fixes on fetched main `71de6f4ff`, claimed 2026-12-18 21:45 CST before source edits after pass 42 was closed. Scope is small non-mine BETA map geometry, dress, signs, props, walkable floors and edges outside the mine: `GreatTreeRoute`, `TreeRoute`, `RusticFinish`, `RusticForms`, `RusticShapes`, `Claim`, `CuttingHouse` and `RusticLook`. Every round fails first, then a small fix lands in BETA and the matching byte-identical map copy.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests in 0.006s`, `FAILED (failures=20)`).
- Focused pass 43: `focused-pass43.log` (`Ran 20 tests in 0.003s`, `OK`).
- Own-lane pins: `own-lane-pins.log` (`Ran 60 tests in 0.012s`, `OK`); stale pin `test_map_pass41_round12` updated for the corrected root flare tilt.
- Map suite: `map-suite.log` (`Ran 1601 tests in 1.232s`, `FAILED (failures=65, errors=1, skipped=825)`); all failures and the error are pre-existing outside-lane pins; no pass 43 or edited-module test failed.
- Origin/main `08ead204c` (card audit pass 43 and pickaxe feel pass 75) was merged keeping both sides; final count mirror is 8769.
- Fix/tests commit `fb1469564`; doc `docs/MAP-AUDIT-PASS43.md`; 20 `map pass 43` TEST ONLY ledger rows; proof rounds `round-01` to `round-20` each with `report.md`, `evidence.json` and `checks.log`.
