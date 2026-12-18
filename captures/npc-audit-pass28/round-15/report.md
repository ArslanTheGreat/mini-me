# NPC audit pass 28 round 15 - DeepWell.start guards Pull remote creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start created, named and attached the Pull RemoteFunction raw, so a failed remote create could error start.
- **Fix:** DeepWell.start wraps Pull creation, naming and attachment inside pcall and sets it nil on failure.
- **Proof method:** `scripts/test/test_npc_pass28_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round15.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round15_guard (scripts.test.test_npc_pass28_round15.NpcPass28Round15.test_round15_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_guard (scripts.test.test_npc_pass28_round15.NpcPass28Round15.test_round15_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
