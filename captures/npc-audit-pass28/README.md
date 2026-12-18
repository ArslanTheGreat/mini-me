# NPC audit pass 28 proofs (TEST ONLY)

20 fresh guard rounds on NPC lane files and the 0a85ff126 play-fault code paths: TalkBox, NpcTalk, People, TownFolk and DeepWell, in byte-identical BETA and map copies. TEST ONLY, 0 Studio Play frames.
Each `round-NN/` holds `report.md`, `evidence.json` and `checks.log` (before-fix fail, after-fix pass, regression summary).
Root logs: `failing-first.log` (all 20 tests before the fixes: Ran 20 tests in 0.016s, FAILED (failures=20)), `focused-pass28.log` (Ran 20 tests in 0.018s, OK), `all-npc.log` (Ran 572 tests in 0.393s, OK, skipped=172). No Luau binary on this VM, so headless Luau specs skip; proof is Python source checks and focused tests.
