# NPC audit pass 31 round 09 - People.blinkEyes guards eyes table check

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.blinkEyes used #eyes raw after a nil check, so a non-table eyes value could error the blink path.
- **Fix:** People.blinkEyes checks type(eyes) == "table" before the length check.
- **Proof method:** `scripts/test/test_npc_pass31_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round09.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round09_guard (scripts.test.test_npc_pass31_round09.NpcPass31Round09.test_round09_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round09_guard (scripts.test.test_npc_pass31_round09.NpcPass31Round09.test_round09_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
