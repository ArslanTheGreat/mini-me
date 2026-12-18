# NPC audit pass 31 round 12 - DeepWell.addDust guards walletShards fallback calls inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.addDust returned walletShards(player) raw on invalid and non-positive amounts, so a wallet read error could error addDust.
- **Fix:** DeepWell.addDust wraps both walletShards fallback reads inside pcall and falls back to 0.
- **Proof method:** `scripts/test/test_npc_pass31_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round12.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round12_guard (scripts.test.test_npc_pass31_round12.NpcPass31Round12.test_round12_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round12_guard (scripts.test.test_npc_pass31_round12.NpcPass31Round12.test_round12_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
