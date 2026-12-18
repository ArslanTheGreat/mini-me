# NPC audit pass 33 round 08 - DeepWell spawnGirls guards buildGirl call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell spawnGirls called buildGirl(girl) raw, so a build error could stop the rest of the girls from spawning.
- **Fix:** DeepWell spawnGirls wraps the buildGirl call inside pcall and skips a failed girl.
- **Proof method:** `scripts/test/test_npc_pass33_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round08.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round08_guard (scripts.test.test_npc_pass33_round08.NpcPass33Round08.test_round08_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round08_guard (scripts.test.test_npc_pass33_round08.NpcPass33Round08.test_round08_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
