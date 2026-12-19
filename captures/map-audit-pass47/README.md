# Map audit pass 47 proofs (TEST ONLY)

Pass 47 is 20 fresh TEST ONLY non-mine physical play and pass 46 guard-follow-up fixes on main `b594903fa` (pass 46 landed), claimed 2026-12-19 before source edits. Focus is the pass 46 guards and pads against walk routes, head clearance, jump-and-stuck spots, Wellmouth travel door arrival and prompts, and FallSave named safe spots. Each round fails first, then a small fix lands in BETA and the map copy; drawn geometry and look are kept.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

- Failing first: `fail-first.log` (`Ran 20 tests in 0.007s`, ``, `FAILED (failures=20)`).
- Focused pass 47: `focused.log` (`Ran 20 tests in 0.003s`, ``, `OK`).
- Own-lane pins: `own-lane.log` (`Ran 140 tests in 0.018s`, ``, `OK`); stale pins refreshed in `test_map_pass45_round01/02/03/05/10`, `test_map_pass46_round02`, `test_map_pass28_round06` and `test_map_pass3_round7`.
- Map suite: `map-suite.log` (`Ran 1681 tests in 0.829s`, ``, `FAILED (failures=66, errors=1, skipped=825)`); all 66 failures and the error are pre-existing outside-lane pins; no pass 41-47 or edited-module test failed.
- Fix/tests commit `1a75f7633`; doc `docs/MAP-AUDIT-PASS47.md`; 20 `map pass 47` TEST ONLY ledger rows; proof rounds `round-01` to `round-20` each with `report.md`, `evidence.json` and `checks.log`.
- BETA/map pairs byte-identical: RusticFinish, RusticLook, TravelDoors, Claim, GreatTreeRoute; FallSave map copy carries its own guards and got the same fixes in both trees.

## Final origin merge

Origin/main `d686ec117` (card audit pass 48, NPC audit pass 48, pickaxe feel pass 82) was merged keeping both sides in `b4c09091a`; pass 47 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9169 in `README.md` and `projects/hidden-gems/progress.json`; after the merge focused pass 47 `Ran 20 tests in 0.004s OK`, own-lane pins `Ran 140 tests in 0.019s OK`, map suite `Ran 1681 tests in 0.762s FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.
