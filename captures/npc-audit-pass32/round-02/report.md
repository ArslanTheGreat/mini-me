# NPC audit pass 32 round 02 - DeepWell.pullMany guards balance walletShards read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pullMany read the balance with walletShards(player) raw, so a wallet read error could abort a bulk pull.
- **Fix:** DeepWell.pullMany wraps the balance read inside pcall and falls back to 0.
- **Proof method:** `scripts/test/test_npc_pass32_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round02.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round02_guard (scripts.test.test_npc_pass32_round02.NpcPass32Round02.test_round02_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round02_guard (scripts.test.test_npc_pass32_round02.NpcPass32Round02.test_round02_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
