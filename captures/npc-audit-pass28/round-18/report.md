# NPC audit pass 28 round 18 - DeepWell.start guards Ready remote creation and bails on missing remote

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start created, named and attached the Ready RemoteEvent raw and kept going when a remote was missing, so later handlers could index nil.
- **Fix:** DeepWell.start wraps Ready creation, naming and attachment inside pcall and stops start early with return nil if remotes or any remote is missing.
- **Proof method:** `scripts/test/test_npc_pass28_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round18.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round18_guard (scripts.test.test_npc_pass28_round18.NpcPass28Round18.test_round18_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_guard (scripts.test.test_npc_pass28_round18.NpcPass28Round18.test_round18_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
