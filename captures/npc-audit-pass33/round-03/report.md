# NPC audit pass 33 round 03 - DeepWell buildPortal guards summon ProximityPrompt inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildPortal created and styled the summon ProximityPrompt raw, so a prompt failure could error the portal build.
- **Fix:** DeepWell buildPortal wraps the summon prompt create and style inside pcall and keeps the prompt parent pcall.
- **Proof method:** `scripts/test/test_npc_pass33_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round03.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round03_guard (scripts.test.test_npc_pass33_round03.NpcPass33Round03.test_round03_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_guard (scripts.test.test_npc_pass33_round03.NpcPass33Round03.test_round03_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
