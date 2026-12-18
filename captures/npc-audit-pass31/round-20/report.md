# NPC audit pass 31 round 20 - DeepWell control Pull guards DeepWell.pull call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell control Pull called DeepWell.pull(who) raw, so a pull error could error the control invoke.
- **Fix:** DeepWell control Pull wraps DeepWell.pull inside pcall and returns a failed result table on error.
- **Proof method:** `scripts/test/test_npc_pass31_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round20.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round20_guard (scripts.test.test_npc_pass31_round20.NpcPass31Round20.test_round20_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_guard (scripts.test.test_npc_pass31_round20.NpcPass31Round20.test_round20_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
