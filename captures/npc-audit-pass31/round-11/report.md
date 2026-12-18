# NPC audit pass 31 round 11 - TownFolk.clearAt guards overlap params create and field write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.clearAt created OverlapParams and wrote FilterDescendantsInstances raw, so a failed params setup could error clearance.
- **Fix:** TownFolk.clearAt wraps params creation and the field write inside pcall and fails closed.
- **Proof method:** `scripts/test/test_npc_pass31_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round11.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round11_guard (scripts.test.test_npc_pass31_round11.NpcPass31Round11.test_round11_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round11_guard (scripts.test.test_npc_pass31_round11.NpcPass31Round11.test_round11_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
