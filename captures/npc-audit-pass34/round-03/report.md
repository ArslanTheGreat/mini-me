# NPC audit pass 34 round 03 - DeepWell spawnGirls guards girls table write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell spawnGirls wrote DeepWell.girls[girl.id] raw, so a table write error could stop girl spawning.
- **Fix:** DeepWell spawnGirls wraps the girls table write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass34_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round03.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round03_guard (scripts.test.test_npc_pass34_round03.NpcPass34Round03.test_round03_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_guard (scripts.test.test_npc_pass34_round03.NpcPass34Round03.test_round03_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
