# NPC audit pass 32 round 03 - DeepWell.pullMany guards p.dust walletShards write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pullMany wrote p.dust = walletShards(player) raw, so a wallet read error could error a paid bulk pull.
- **Fix:** DeepWell.pullMany wraps the walletShards read inside pcall and keeps p.dust on failure.
- **Proof method:** `scripts/test/test_npc_pass32_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round03.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round03_guard (scripts.test.test_npc_pass32_round03.NpcPass32Round03.test_round03_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_guard (scripts.test.test_npc_pass32_round03.NpcPass32Round03.test_round03_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
