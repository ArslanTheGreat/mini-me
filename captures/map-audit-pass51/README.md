# Map audit pass 51 proofs (TEST ONLY)

Pass 51 is 20 fresh TEST ONLY non-mine scenery collision, touch, query and clearance fixes on main `a721795b2` (pass 50 landed), claimed 2026-12-19 before source edits. Focus is the rocks, boulders, trunks, roots, branches, bushes, flowers, stumps and debris built by `RusticForms`, `RusticShapes`, `RusticLook`, `Clutter` and `GreatTreeRoute`: solid trunks, root flares, rock slabs and big props; hidden old shapes losing colliders, touch handlers and query hits; thin queue rail, lantern stand post and pulley post losing collision; Great Tree walk surfaces answering query rays. Look is unchanged.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' active files were not touched.

All five edited files (`RusticForms`, `RusticShapes`, `RusticLook`, `Clutter`, `GreatTreeRoute`) are byte-identical in BETA and the map.

- Failing first: `fail-first.log` (`Ran 20 tests in 0.008s`, `FAILED (failures=20)`).
- Focused pass 51: `focused.log` (`Ran 20 tests in 0.003s`, `OK`).
- Own-lane pins: `own-lane.log` (`Ran 180 tests in 0.024s`, `OK`); stale pins refreshed in `test_map_pass41_round20`, `test_map_pass44_round02`, `test_map_pass44_round05`, `test_map_pass44_round06`, `test_map_pass34_round14` and `test_map_pass34_round15`.
- Map suite: `map-suite.log` (`Ran 1761 tests in 0.925s`, `FAILED (failures=68, errors=1, skipped=825)`); 66 failures are prior outside-lane pins, 2 are the pass 49 map pins `test_map_pass19_round12` and `test_map_pass19_round13` broken by origin card pass 50 changing `GirlCompanions`, and 1 error `test_map_pass35_round9.test_guard` is pre-existing. No pass 41-51 or edited-module test failed.
- Fix/tests commit `2889cc243`; doc `docs/MAP-AUDIT-PASS51.md`; 20 `map pass 51` TEST ONLY ledger rows; proof rounds `round-01` to `round-20` each with `report.md`, `evidence.json` and `checks.log`.

## Final origin merge

Origin/main `fd6f17622` (card audit pass 52 and pickaxe feel pass 87/88) was merged keeping both sides in `c53c1ae50`; pass 51 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9489; after merge focused pass 51 `Ran 20 tests in 0.003s OK`, own-lane pins `Ran 180 tests in 0.024s OK`, map suite `Ran 1761 tests in 0.933s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by origin card pass 50, and 1 pre-existing error; no pass 51 or edited-module failure. Proof ledger clean, `QUEUE OK`.
