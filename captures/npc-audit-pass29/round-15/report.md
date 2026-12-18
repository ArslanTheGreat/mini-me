# NPC audit pass 29 round 15 - NpcTalk lastLineFor guards detached fallback inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.lastLineFor created the detached fallback StringValue raw, so a failed fallback could error the talk setup.
- **Fix:** NpcTalk.lastLineFor wraps the detached fallback StringValue creation inside pcall and returns nil on failure.
- **Proof method:** `scripts/test/test_npc_pass29_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round15.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round15_guard (scripts.test.test_npc_pass29_round15.NpcPass29Round15.test_round15_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_guard (scripts.test.test_npc_pass29_round15.NpcPass29Round15.test_round15_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
