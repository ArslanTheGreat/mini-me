# NPC audit pass 27 proofs (TEST ONLY)

20 fresh guard rounds on TalkBox, NpcTalk, People, TownFolk and DeepWell, in byte-identical BETA and map copies. TEST ONLY, 0 Studio Play frames.
Each `round-NN/` holds `report.md`, `evidence.json` and `checks.log` (before-fix fail, after-fix pass, regression summary).
Root logs: `failing-first.log` (all 20 tests on baseline 375d0d64f: Ran 20 tests in 0.243s, FAILED (failures=20) - every test failed), `failing-first-rounds.log` (per-round fail logs), `focused-pass27.log` (Ran 20 tests in 0.023s, OK on final merged tree df492bc6a), `all-npc-tests.log` (Ran 547 tests in 9.651s, OK, skipped 12 on final merged tree df492bc6a), `maintain-final.log` (Ran 7501 tests in 170.804s, FAILED failures=476 skipped=1722 on final merged tree; first shown failure test_world_pass5_round3.test_mouth_lamp outside NPC lane).
Real Studio Play proof on TahaLaptop is still owed; one real proof is enough.
