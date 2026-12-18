# NPC audit pass 35 round 08 - TownFolk.pathSamples guards sample point creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.pathSamples built each sample Vector3 raw, so a bad arithmetic value could error path sampling.
- **Fix:** TownFolk.pathSamples wraps each sample Vector3 creation inside pcall and inserts only a valid sample.
- **Proof method:** `scripts/test/test_npc_pass35_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass35_round08.py` (fix commit `4737f3189`)
- **Before fix:** exit 1 (`FAIL: test_round08_guard (scripts.test.test_npc_pass35_round08.NpcPass35Round08.test_round08_guard)`; baseline 20 tests had 17 failures and 3 slice errors)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass35/focused-pass35.log`)
- **Regression:** all NPC tests passed (`Ran 712 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round08_guard (scripts.test.test_npc_pass35_round08.NpcPass35Round08.test_round08_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
