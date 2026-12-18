# NPC audit pass 31 round 06 - People.build guards desc scale writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build wrote the description height, width, depth, head, body type, proportion and shirt graphic fields raw, so a failed write could error the build.
- **Fix:** People.build wraps the seven description scale writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass31_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round06.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round06_guard (scripts.test.test_npc_pass31_round06.NpcPass31Round06.test_round06_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round06_guard (scripts.test.test_npc_pass31_round06.NpcPass31Round06.test_round06_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
