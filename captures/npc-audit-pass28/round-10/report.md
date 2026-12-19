# NPC audit pass 28 round 10 - NpcTalk start guards attachClick call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called attachClick(model) raw, so a failed click detector setup could error the model loop.
- **Fix:** NpcTalk.start wraps attachClick(model) inside pcall.
- **Proof method:** `scripts/test/test_npc_pass28_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round10.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round10_guard (scripts.test.test_npc_pass28_round10.NpcPass28Round10.test_round10_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round10_guard (scripts.test.test_npc_pass28_round10.NpcPass28Round10.test_round10_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
