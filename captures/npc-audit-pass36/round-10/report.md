# NPC audit pass 36 round 10 - NpcTalk clickSpeak guards second press last clear inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk clickSpeak cleared last[player] raw on the second press, so a table write error could error the close.
- **Fix:** NpcTalk clickSpeak wraps the last clear inside pcall.
- **Proof method:** `scripts/test/test_npc_pass36_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass36_round10.py` (fix commit `80abd4384`)
- **Before fix:** exit 1 (`FAIL: test_round10_guard (scripts.test.test_npc_pass36_round10.NpcPass36Round10.test_round10_guard)`; baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass36/focused-pass36.log`)
- **Regression:** all NPC tests passed (`Ran 732 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round10_guard (scripts.test.test_npc_pass36_round10.NpcPass36Round10.test_round10_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
