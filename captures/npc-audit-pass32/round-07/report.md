# NPC audit pass 32 round 07 - DeepWell part helper guards Part creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell part helper created Instance.new("Part") raw, so a failed part creation could error the portal build.
- **Fix:** DeepWell part helper wraps Part creation inside pcall and returns nil on failure.
- **Proof method:** `scripts/test/test_npc_pass32_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round07.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round07_guard (scripts.test.test_npc_pass32_round07.NpcPass32Round07.test_round07_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round07_guard (scripts.test.test_npc_pass32_round07.NpcPass32Round07.test_round07_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
