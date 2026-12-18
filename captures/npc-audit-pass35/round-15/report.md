# NPC audit pass 35 round 15 - People.build guards area trim call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called trimmed(cfg.area) raw after the string type check, so a trim error could error the build.
- **Fix:** People.build wraps the area trim call inside pcall and keeps the area fallback.
- **Proof method:** `scripts/test/test_npc_pass35_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass35_round15.py` (fix commit `4737f3189`)
- **Before fix:** exit 1 (`FAIL: test_round15_guard (scripts.test.test_npc_pass35_round15.NpcPass35Round15.test_round15_guard)`; baseline 20 tests had 17 failures and 3 slice errors)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass35/focused-pass35.log`)
- **Regression:** all NPC tests passed (`Ran 712 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_guard (scripts.test.test_npc_pass35_round15.NpcPass35Round15.test_round15_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
