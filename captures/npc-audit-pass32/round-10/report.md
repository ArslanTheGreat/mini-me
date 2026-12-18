# NPC audit pass 32 round 10 - DeepWell buildPortal guards beam PointLight inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildPortal created and styled the beam PointLight raw, so a failed light setup could error the portal build.
- **Fix:** DeepWell buildPortal wraps beam CastShadow and beam PointLight creation, style and parent inside pcall.
- **Proof method:** `scripts/test/test_npc_pass32_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round10.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round10_guard (scripts.test.test_npc_pass32_round10.NpcPass32Round10.test_round10_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round10_guard (scripts.test.test_npc_pass32_round10.NpcPass32Round10.test_round10_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
