# Map audit pass 50 proofs (TEST ONLY)

Pass 50 is 20 fresh TEST ONLY non-mine map sign and board fixes on main `e97962980` (pass 49 landed), claimed 2026-12-19 before source edits. Focus is the text and signs built by the map modules: CUTTING HOUSE board, claim plot sign boards, carved junction sign, travel door name plates and the Great Tree climb mark. Checks cover text facing, flush fit, no z-fight, no post or rock burial, readable canvas aspect and label inset on thin and wide boards, tilted sign geometry, and clearance from pass 48 prompt radii and the walk path.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

All five edited files (`CuttingHouse`, `Claim`, `Clutter`, `TravelDoors`, `GreatTreeRoute`) are byte-identical in BETA and the map.

- Failing first: `fail-first.log` (`Ran 20 tests in 0.007s`, ``, `FAILED (failures=20)`).
- Focused pass 50: `focused.log` (`Ran 20 tests in 0.004s`, ``, `OK`).
- Own-lane pins: `own-lane.log` (`Ran 180 tests in 0.028s`, ``, `OK`); stale pins refreshed in `test_map_pass43_round02` (ring now in `markCF`) and `test_map_pass44_round18` (mark now on `boardCF` at 0.095).
- Map suite: `map-suite.log` (`Ran 1741 tests in 0.859s`, ``, `FAILED (failures=68, errors=1, skipped=825)`); 66 failures are prior outside-lane pins, 2 are the pass 49 map pins `test_map_pass19_round12` and `test_map_pass19_round13` broken by origin card pass 50 changing `GirlCompanions`, and 1 error `test_map_pass35_round9.test_guard` is pre-existing. No pass 41-50 or edited-module test failed.
- Fix/tests commit `78ae71b29`; doc `docs/MAP-AUDIT-PASS50.md`; 20 `map pass 50` TEST ONLY ledger rows; proof rounds `round-01` to `round-20` each with `report.md`, `evidence.json` and `checks.log`.

## Final origin merge

Origin/main `45ed4fd0d` (pickaxe feel pass 86) was merged keeping both sides in `bd1a4f42f`; pass 50 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9369; after merge focused pass 50 `Ran 20 tests in 0.003s OK`, own-lane pins `Ran 180 tests in 0.024s OK`, map suite `Ran 1741 tests in 1.015s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by origin card pass 50, and 1 pre-existing error; no pass 50 or edited-module failure. Proof ledger clean, `QUEUE OK`.

## Final origin merge 2

Origin/main `943c86477` (card audit pass 51) was merged keeping both sides in `cc00dbfbb`; pass 50 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9389; after merge focused pass 50 `Ran 20 tests in 0.003s OK`, own-lane pins `Ran 180 tests in 0.025s OK`, map suite `Ran 1741 tests in 0.761s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by card pass 50, and 1 pre-existing error; no pass 50 or edited-module failure. Proof ledger clean, `QUEUE OK`.
