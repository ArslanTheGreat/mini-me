# NPC audit pass 28 round 02 - People r6RigOk guards the R6 enum lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.r6RigOk compared RigType with Enum.HumanoidRigType.R6 raw, so a failed enum lookup could error the check.
- **Fix:** People.r6RigOk reads Enum.HumanoidRigType.R6 inside pcall and rejects a non-matching rig only after the guarded read.
- **Proof method:** `scripts/test/test_npc_pass28_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round02.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round02_guard (scripts.test.test_npc_pass28_round02.NpcPass28Round02.test_round02_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round02_guard (scripts.test.test_npc_pass28_round02.NpcPass28Round02.test_round02_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
