# NPC audit pass 30 round 10 - NpcTalk linesFor guards clipLine call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.linesFor called clipLine(chosen[index]) raw per line, so a failed clip could error line selection.
- **Fix:** NpcTalk.linesFor wraps clipLine inside pcall and skips a failed line.
- **Proof method:** `scripts/test/test_npc_pass30_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round10.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round10_guard (scripts.test.test_npc_pass30_round10.NpcPass30Round10.test_round10_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round10_guard (scripts.test.test_npc_pass30_round10.NpcPass30Round10.test_round10_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
