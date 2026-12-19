# Map audit pass 49 proofs (TEST ONLY)

Pass 49 is 20 fresh TEST ONLY non-mine spawn and respawn fixes on main `804eab7f7` (pass 48 landed), claimed 2026-12-19 before source edits. Focus is every way a player starts or restarts on the map: fresh join and rejoin spawn floor and facing, death respawn points, ServerGuard return and FallSave return on every named spot with headroom, spawn near NPCs or events, and join in the middle of a save load with no 0,0,0 or floating wait. Each round failed first, then a small fix landed in BETA and the map copy; drawn look is kept.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

Both edited files, `ServerGuard.luau` and `FallSave.luau`, are byte-identical in BETA and the map. The map copy already carried extra map spawn handling, Hollow spots and guard clauses; both copies now keep those and the pass 49 fixes.

- Failing first: `fail-first.log` (`Ran 20 tests in 0.006s`, ``, `FAILED (failures=20)`).
- Focused pass 49: `focused.log` (`Ran 20 tests in 0.003s`, ``, `OK`).
- Own-lane pins: `own-lane.log` (`Ran 180 tests in 0.026s`, ``, `OK`).
- Map suite: `map-suite.log` (`Ran 1721 tests in 1.011s`, ``, `FAILED (failures=66, errors=1, skipped=825)`); all 66 failures and the error are pre-existing outside-lane pins; no pass 41-49 or edited-module test failed.
- Fix/tests commit `ec55ee5bc`; doc `docs/MAP-AUDIT-PASS49.md`; 20 `map pass 49` TEST ONLY ledger rows; proof rounds `round-01` to `round-20` each with `report.md`, `evidence.json` and `checks.log`.
