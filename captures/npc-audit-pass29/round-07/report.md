# NPC audit pass 29 round 07 - People build guards arm and head colour writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build wrote arm and head Color and Material raw, so a failed part write could error the build.
- **Fix:** People.build wraps arm and head colour writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass29_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round07.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round07_guard (scripts.test.test_npc_pass29_round07.NpcPass29Round07.test_round07_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round07_guard (scripts.test.test_npc_pass29_round07.NpcPass29Round07.test_round07_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
