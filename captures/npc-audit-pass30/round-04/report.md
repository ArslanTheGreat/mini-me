# NPC audit pass 30 round 04 - People faceOn guards mouth Frame creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.faceOn created, styled and parented the mouth Frame raw, so a failed mouth build could error the face build.
- **Fix:** People.faceOn wraps mouth Frame creation, style and parent inside pcall and stores mouthFrame.
- **Proof method:** `scripts/test/test_npc_pass30_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round04.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round04_guard (scripts.test.test_npc_pass30_round04.NpcPass30Round04.test_round04_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_guard (scripts.test.test_npc_pass30_round04.NpcPass30Round04.test_round04_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
