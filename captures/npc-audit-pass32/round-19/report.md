# NPC audit pass 32 round 19 - TalkBox.hide guards giveWalkBack call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.hide called giveWalkBack raw, so a walk restore error could skip the rest of hide.
- **Fix:** TalkBox.hide wraps giveWalkBack inside pcall.
- **Proof method:** `scripts/test/test_npc_pass32_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round19.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round19_guard (scripts.test.test_npc_pass32_round19.NpcPass32Round19.test_round19_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round19_guard (scripts.test.test_npc_pass32_round19.NpcPass32Round19.test_round19_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
