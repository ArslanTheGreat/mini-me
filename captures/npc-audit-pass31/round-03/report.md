# NPC audit pass 31 round 03 - NpcTalk start guards wiredPrompts write and disconnects on failure

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start wrote wiredPrompts[prompt] = true raw after a connect, so a bad prompt key could error start or leave a live connection.
- **Fix:** NpcTalk.start wraps the wiredPrompts write inside pcall and disconnects the connection when the write fails.
- **Proof method:** `scripts/test/test_npc_pass31_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round03.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round03_guard (scripts.test.test_npc_pass31_round03.NpcPass31Round03.test_round03_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_guard (scripts.test.test_npc_pass31_round03.NpcPass31Round03.test_round03_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
