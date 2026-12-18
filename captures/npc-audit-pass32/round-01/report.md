# NPC audit pass 32 round 01 - DeepWell.state guards walletShards read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.state returned walletShards(player) raw, so a wallet read error could error state.
- **Fix:** DeepWell.state wraps the walletShards read inside pcall and keeps p.dust on failure.
- **Proof method:** `scripts/test/test_npc_pass32_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round01.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round01_guard (scripts.test.test_npc_pass32_round01.NpcPass32Round01.test_round01_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round01_guard (scripts.test.test_npc_pass32_round01.NpcPass32Round01.test_round01_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
