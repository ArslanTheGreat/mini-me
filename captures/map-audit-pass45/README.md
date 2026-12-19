# Map audit pass 45 proofs (TEST ONLY)

Pass 45 is 20 fresh TEST ONLY non-mine map walkability fixes on fetched main `2d9c845aa`, claimed 2026-12-18 22:29 CST before source edits after pass 44 was closed. Scope is how the town and streets walk in Play: great tree climb deck rails, flights, rope bridges, hollow trunk doorway, lookout stair, street and landing terrace stairs and their hidden ramps, climb props and claim pads in `GreatTreeRoute`, `RusticLook`, `Clutter` and `Claim`. Every round fails first, then a small fix lands in BETA and the matching byte-identical map copy.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests in 0.005s`, `FAILED (failures=20)`).
- Focused pass 45: `focused-pass45.log` (`Ran 20 tests in 0.003s`, `OK`).
- Own-lane pins: `own-lane-pins.log` (`Ran 100 tests in 0.013s`, `OK`); stale pins refreshed in passes 2, 3 and 43 plus `test_map_pass43_round10`.
- Map suite: `map-suite.log` (after the final origin merge `Ran 1641 tests in 0.763s`, `FAILED (failures=66, errors=1, skipped=825)`); all failures and the error are pre-existing outside-lane pins; no pass 41-45 or edited-module test failed.
- Origin/main `7724a3efa` (pickaxe feel pass 77) was merged keeping both sides in `f0861a3d3`, then origin/main `4c69f9b73` (pickaxe feel passes 78-79, NPC audit pass 46, card audit pass 46) was merged keeping both sides in `b3b7f1d7e`; final count mirror is 8989 and the final map suite ran 1641 tests with 66 pre-existing outside-lane failures and 1 error.
- Fix/tests commit `85fc1188a`; doc `docs/MAP-AUDIT-PASS45.md`; 20 `map pass 45` TEST ONLY ledger rows; proof rounds `round-01` to `round-20` each with `report.md`, `evidence.json` and `checks.log`.
