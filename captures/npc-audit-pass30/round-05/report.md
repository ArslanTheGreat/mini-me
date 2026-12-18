# NPC audit pass 30 round 05 - People faceOn guards mouth UICorner creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.faceOn created the mouth UICorner raw, so a failed corner build could error the face build.
- **Fix:** People.faceOn wraps mouth UICorner creation, corner radius and parent inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round05.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round05_guard (scripts.test.test_npc_pass30_round05.NpcPass30Round05.test_round05_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round05_guard (scripts.test.test_npc_pass30_round05.NpcPass30Round05.test_round05_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
