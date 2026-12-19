# Map audit pass 44 proofs (TEST ONLY)

Pass 44 is 20 fresh TEST ONLY non-mine map fixes on fetched main `b63bb8c74`, claimed 2026-12-18 22:17 CST before source edits after pass 43 was closed. Scope is pass 43 joint seams and town/street props in `Claim`, `RusticLook` and `Clutter`: hoist rope, windlass drum/rope/crank, cart wheels, street and landing stairs, rope bridge, lantern string posts, crates, boards, rope hook, pulley basket, shrines and carved sign. Every round fails first, then a small fix lands in BETA and the matching byte-identical map copy.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so **0 Studio Play frames** exist in this pass; real Studio Play proof on TahaLaptop is owed. TEST ONLY, no Studio writes, no save, no publish. SAVE-LOCK, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.

- Failing first: `failing-first.log` (`Ran 20 tests in 0.005s`, `FAILED (failures=20)`).
- Focused pass 44: `focused-pass44.log` (`Ran 20 tests in 0.003s`, `OK`).
- Own-lane pins: `own-lane-pins.log` (`Ran 80 tests in 0.011s`, `OK`); stale pins refreshed in passes 41-43.
- Map suite: `map-suite.log` (`Ran 1621 tests in 0.812s`, `FAILED (failures=65, errors=1, skipped=825)`); all failures and the error are pre-existing outside-lane pins; no pass 44 or edited-module test failed.
- Origin/main `39931382c` (card audit pass 45 kept) was merged keeping both sides; final count mirror is 8869.
- Fix/tests commit `7f5b6634b`; doc `docs/MAP-AUDIT-PASS44.md`; 20 `map pass 44` TEST ONLY ledger rows; proof rounds `round-01` to `round-20` each with `report.md`, `evidence.json` and `checks.log`.
