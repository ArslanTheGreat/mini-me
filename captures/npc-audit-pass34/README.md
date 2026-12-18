# NPC audit pass 34 proofs (TEST ONLY)

20 fresh guard rounds on TalkBox, NpcTalk, People, TownFolk and DeepWell, in byte-identical BETA and map copies. TEST ONLY, 0 Studio Play frames.
This cycle was briefed as pass 28 and began on `7c6b41dc7`; origin concurrently closed pass 28 (`78e58e0d1`) and pass 29 (`6cce3f1a6`), so this cycle renumbered to pass 29 in `8643c197b` and then pass 34 in `9c5e5f189`, keeping both origin passes untouched.
Each `round-NN/` holds `report.md`, `evidence.json` and `checks.log` (before-fix fail, after-fix pass, regression summary).
Root logs: `failing-first.log` (all 20 tests on baseline 7c6b41dc7: Ran 20 tests in 0.177s, FAILED (failures=20) - every test failed), `failing-first-rounds.log` (per-round fail logs), `focused-pass34.log` (20 OK), `focused-pass29-origin.log` (20 OK), `focused-pass28-origin.log` (20 OK), `all-npc-tests.log` (612 OK, skipped 12 with the real Luau binary in the worktree on final merged tree `b5332b6a4`), plus `count-mirror.log` (mirror 7617), `board-tests.log` (`Ran 69 tests in 1.390s OK (skipped=27)`), `proof-ledger.log` (4155 TEST ONLY rows) and `queue-check.log` (QUEUE OK).
Real Studio Play proof on TahaLaptop is still owed; one real proof is enough. The main BETA map mine was not edited, tested, inspected or walked.
