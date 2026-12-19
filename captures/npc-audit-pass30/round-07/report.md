# NPC audit pass 30 round 07 - People.build guards R6 rig failure warn inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called warn with model tostring on an R6 rig failure raw, so a failed warn string could error the failure path.
- **Fix:** People.build wraps both R6 rig failure warn calls inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round07.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round07_guard (scripts.test.test_npc_pass30_round07.NpcPass30Round07.test_round07_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round07_guard (scripts.test.test_npc_pass30_round07.NpcPass30Round07.test_round07_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
