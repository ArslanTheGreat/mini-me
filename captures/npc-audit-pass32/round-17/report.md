# NPC audit pass 32 round 17 - NpcTalk.customLinesFor guards string.gmatch inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.customLinesFor called string.gmatch(raw) raw, so a malformed line string could error the custom line split.
- **Fix:** NpcTalk.customLinesFor wraps string.gmatch inside pcall and returns nil on failure.
- **Proof method:** `scripts/test/test_npc_pass32_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round17.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round17_guard (scripts.test.test_npc_pass32_round17.NpcPass32Round17.test_round17_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_guard (scripts.test.test_npc_pass32_round17.NpcPass32Round17.test_round17_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
