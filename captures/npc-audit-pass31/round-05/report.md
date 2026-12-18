# NPC audit pass 31 round 05 - People.build guards desc colour writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build wrote the six HumanoidDescription colour fields raw, so a failed write could error the build.
- **Fix:** People.build wraps the six description colour writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass31_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round05.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round05_guard (scripts.test.test_npc_pass31_round05.NpcPass31Round05.test_round05_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round05_guard (scripts.test.test_npc_pass31_round05.NpcPass31Round05.test_round05_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
