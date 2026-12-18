# NPC audit pass 33 round 20 - DeepWell.cheer guards model Parent read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.cheer read model.Parent raw before the cheer attribute write, so a Parent read error could error cheer.
- **Fix:** DeepWell.cheer wraps the model Parent read inside pcall and returns early on failure, keeping the legacy parent check.
- **Proof method:** `scripts/test/test_npc_pass33_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round20.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round20_guard (scripts.test.test_npc_pass33_round20.NpcPass33Round20.test_round20_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_guard (scripts.test.test_npc_pass33_round20.NpcPass33Round20.test_round20_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
