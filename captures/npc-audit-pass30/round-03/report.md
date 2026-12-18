# NPC audit pass 30 round 03 - People faceOn guards brow Frame creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.faceOn created, styled and parented each brow Frame raw, so a failed brow build could error the face build.
- **Fix:** People.faceOn wraps brow Frame creation, style and parent inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round03.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round03_guard (scripts.test.test_npc_pass30_round03.NpcPass30Round03.test_round03_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_guard (scripts.test.test_npc_pass30_round03.NpcPass30Round03.test_round03_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
