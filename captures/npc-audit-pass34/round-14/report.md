# NPC audit pass 34 round 14 - People.walkLoop guards root lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop looked up HumanoidRootPart raw, so a lookup error could error the walker setup.
- **Fix:** People.walkLoop wraps the walker root lookup inside pcall and keeps the root IsA guard.
- **Proof method:** `scripts/test/test_npc_pass34_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round14.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round14_guard (scripts.test.test_npc_pass34_round14.NpcPass34Round14.test_round14_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round14_guard (scripts.test.test_npc_pass34_round14.NpcPass34Round14.test_round14_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
