# NPC audit pass 34 round 05 - TownFolk.clearOfDoors guards delta subtraction inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.clearOfDoors subtracted door position fields before the type check, so a malformed value could error the scan.
- **Fix:** TownFolk.clearOfDoors wraps the delta subtraction inside pcall and drops bad values.
- **Proof method:** `scripts/test/test_npc_pass34_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round05.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round05_guard (scripts.test.test_npc_pass34_round05.NpcPass34Round05.test_round05_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round05_guard (scripts.test.test_npc_pass34_round05.NpcPass34Round05.test_round05_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
