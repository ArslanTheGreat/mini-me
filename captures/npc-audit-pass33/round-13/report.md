# NPC audit pass 33 round 13 - NpcTalk.linesFor guards name lower conversion inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.linesFor lowered and stringified the name raw, so a bad name value could error line selection.
- **Fix:** NpcTalk.linesFor wraps the name lower conversion inside pcall and falls back to an empty string.
- **Proof method:** `scripts/test/test_npc_pass33_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round13.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round13_guard (scripts.test.test_npc_pass33_round13.NpcPass33Round13.test_round13_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass33_round13.NpcPass33Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
