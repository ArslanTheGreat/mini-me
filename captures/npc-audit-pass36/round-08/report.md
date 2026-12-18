# NPC audit pass 36 round 08 - TownFolk.start guards loop summary print inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start printed the loop summary raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps the loop summary print inside pcall.
- **Proof method:** `scripts/test/test_npc_pass36_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass36_round08.py` (fix commit `80abd4384`)
- **Before fix:** exit 1 (`FAIL: test_round08_guard (scripts.test.test_npc_pass36_round08.NpcPass36Round08.test_round08_guard)`; baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass36/focused-pass36.log`)
- **Regression:** all NPC tests passed (`Ran 732 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round08_guard (scripts.test.test_npc_pass36_round08.NpcPass36Round08.test_round08_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
