# NPC audit pass 34 round 01 - DeepWell buildGirl guards People.build call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildGirl called People.build raw, so a build error could error the girl build.
- **Fix:** DeepWell buildGirl wraps the People.build call inside pcall and returns nil when it fails.
- **Proof method:** `scripts/test/test_npc_pass34_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round01.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round01_guard (scripts.test.test_npc_pass34_round01.NpcPass34Round01.test_round01_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round01_guard (scripts.test.test_npc_pass34_round01.NpcPass34Round01.test_round01_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
