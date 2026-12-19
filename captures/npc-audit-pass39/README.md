# NPC audit pass 39 proofs (TEST ONLY)

20 fresh guard rounds on TalkBox, NpcTalk, People, TownFolk and DeepWell in byte-identical BETA and map copies. TEST ONLY, 0 Studio Play frames.
Origin closed NPC pass 38 on main (`3cdd06bcf`) while this cycle ran, so the work was renumbered to pass 39 and origin pass 38 stays untouched. Fix/tests commit `c2e888415`; origin/main `299d74d7d` merged keeping both sides in `f1f46ce25`; the origin DeepWell portal Rim `DepthMode` fix is kept and the old pass 37 round 18 pin is refreshed.
Each `round-NN/` holds `report.md`, `evidence.json` and `checks.log`.
Root logs: `failing-first.log` (all 20 tests before fixes: Ran 20 tests in 0.210s FAILED (failures=20)), `focused-pass39.log` (Ran 20 tests in 0.217s OK), `all-npc.log` (Ran 792 tests in 9.652s OK (skipped=12)). Proof is Python source checks, not Studio Play.
