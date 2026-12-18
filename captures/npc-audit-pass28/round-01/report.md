# NPC audit pass 28 round 01 - People.build guards the R6 rig check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called r6RigOk raw in the initial build and in the one R6 retry, so a throwing rig check could error the build instead of rejecting the rig.
- **Fix:** People.build wraps both r6RigOk calls inside pcall and treats a failed check as a bad rig.
- **Proof method:** `scripts/test/test_npc_pass28_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round01.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round01_guard (scripts.test.test_npc_pass28_round01.NpcPass28Round01.test_round01_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round01_guard (scripts.test.test_npc_pass28_round01.NpcPass28Round01.test_round01_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
