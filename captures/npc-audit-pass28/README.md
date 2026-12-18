# NPC audit pass 28 proofs (TEST ONLY)

20 fresh guard rounds on TalkBox, NpcTalk, People, TownFolk and DeepWell, in byte-identical BETA and map copies. TEST ONLY, 0 Studio Play frames.
Each `round-NN/` holds `report.md`, `evidence.json` and `checks.log` (before-fix fail, after-fix pass, regression summary).
Root logs: `failing-first.log` (all 20 tests on baseline 7c6b41dc7: Ran 20 tests in 0.177s, FAILED (failures=20) - every test failed), `failing-first-rounds.log` (per-round fail logs), `focused-pass28.log` (20 OK), `all-npc-tests.log` (572 OK, skipped 12 with the real Luau binary in the worktree on the final merged tree), plus `count-mirror.log` (mirror 7554), `board-tests.log` (`Ran 69 tests OK (skipped=27)`), `proof-ledger.log` (4093 TEST ONLY rows) and `queue-check.log` (QUEUE OK).
Real Studio Play proof on TahaLaptop is still owed; one real proof is enough. The main BETA map mine was not edited, tested, inspected or walked.
