# NPC audit pass 26 proofs (TEST ONLY)

20 fresh guard rounds on TalkBox, NpcTalk, People, TownFolk and DeepWell, in byte-identical BETA and map copies. TEST ONLY, 0 Studio Play frames.
Each `round-NN/` holds `report.md`, `evidence.json` and `checks.log` (before-fix fail, after-fix pass, regression summary).
Root logs: `failing-first.log` (all 20 tests on baseline b3c152ba7: Ran 20 tests in 0.122s, FAILED (failures=20) - every test failed), `failing-first-rounds.log` (per-round fail logs), `focused-pass26.log` (20 OK on final merged tree after origin/main 139e5297c in e4222df32, origin/main 2a90b8958 in 50badbf61, and origin/main 6c54de8c6 in b6f8cc40e), `all-npc-tests.log` (527 OK, skipped 12 on that final tree), `audit-tests.log` (12 OK: map audit loop and R6 audit on that final tree), `maintain.log` (maintain --check on merged tree 50badbf61 before card look pass 25 close merge: Ran 7402 tests in 153.215s, FAILED (failures=475, skipped=1722), outside-lane failures only).
Real Studio Play proof on TahaLaptop is still owed; one real proof is enough.
