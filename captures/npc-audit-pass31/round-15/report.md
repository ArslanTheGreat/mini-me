# NPC audit pass 31 round 15 - DeepWell.paidPull guards failed walletShards call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.paidPull read walletShards(player) raw in the failed-pull result, so a wallet read error could mask the failure.
- **Fix:** DeepWell.paidPull wraps the walletShards read inside pcall and falls back to 0.
- **Proof method:** `scripts/test/test_npc_pass31_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round15.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round15_guard (scripts.test.test_npc_pass31_round15.NpcPass31Round15.test_round15_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_guard (scripts.test.test_npc_pass31_round15.NpcPass31Round15.test_round15_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
