# NPC audit pass 31 round 17 - DeepWell.pull guards p.dust walletShards write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pull wrote p.dust = walletShards(player) raw after the spend, so a wallet read error could error a paid pull.
- **Fix:** DeepWell.pull wraps the walletShards read inside pcall and keeps p.dust when the read fails.
- **Proof method:** `scripts/test/test_npc_pass31_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round17.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round17_guard (scripts.test.test_npc_pass31_round17.NpcPass31Round17.test_round17_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_guard (scripts.test.test_npc_pass31_round17.NpcPass31Round17.test_round17_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
