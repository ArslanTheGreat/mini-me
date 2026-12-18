# NPC audit pass 35 round 05 - TownFolk.start guards spot report print inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start printed each spot report raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps the spot report print inside pcall.
- **Proof method:** `scripts/test/test_npc_pass35_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass35_round05.py` (fix commit `4737f3189`)
- **Before fix:** exit 1 (`FAIL: test_round05_guard (scripts.test.test_npc_pass35_round05.NpcPass35Round05.test_round05_guard)`; baseline 20 tests had 17 failures and 3 slice errors)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass35/focused-pass35.log`)
- **Regression:** all NPC tests passed (`Ran 712 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round05_guard (scripts.test.test_npc_pass35_round05.NpcPass35Round05.test_round05_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
