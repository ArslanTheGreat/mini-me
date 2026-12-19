# Map audit pass 46 proofs (TEST ONLY)

Pass 46 is 20 fresh TEST ONLY non-mine edge and boundary fixes on main `ead809ae6` (pass 45 landed), claimed 2026-12-19 before source edits. Scope is the edges and boundaries the walking passes did not cover: town and terrace outer edges, cliff and deck edges, stair sides, drawn-floor collision matching, paths out of town through the travel doors, signs and markers at junctions, and void-fall safety in the server map modules. Each round fails first, then a small fix lands in BETA and the map copy; no look changes are intended and drawn geometry is kept.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

- Failing first: `fail-first.log` (`Ran 20 tests in 0.006s`, `FAILED (failures=20)`).
- Focused pass 46: `focused-pass46.log` (`Ran 20 tests in 0.003s`, `OK`).
- Own-lane pins: `own-lane-pins.log` (`Ran 120 tests in 0.015s`, `OK`); stale pin refreshed in `test_map_pass43_round04` (roof post pin).
- Map suite: `map-suite.log` (`Ran 1661 tests in 0.890s`, `FAILED (failures=66, errors=1, skipped=825)`); all 66 failures and the error are pre-existing outside-lane pins; no pass 41-46 or edited-module test failed.
- Origin/main `7a8090507` was merged keeping both sides in `94fe0c867`; after the merge focused pass 46 `Ran 20 tests in 0.007s OK`, own-lane pins `Ran 120 tests in 0.020s OK`, map suite `Ran 1661 tests in 0.904s FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, full count mirror 9069, proof ledger clean and `QUEUE OK`.
- Fix/tests commit `ec943d64d`; doc `docs/MAP-AUDIT-PASS46.md`; 20 `map pass 46` TEST ONLY ledger rows; proof rounds `round-01` to `round-20` each with `report.md`, `evidence.json` and `checks.log`.

Final origin merge: origin/main `cd4138b71` (card audit pass 48, pickaxe feel pass 81) merged keeping both sides in `f8eea5ee0`; final count mirror 9109; focused 20 OK, own-lane pins 120 OK, map suite 1661 tests with 66 pre-existing outside-lane failures and 1 error, proof ledger clean, `QUEUE OK`.
