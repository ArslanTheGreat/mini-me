# NPC audit pass 29 round 11 - People build guards humanoid health writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build wrote humanoid MaxHealth, Health and BreakJointsOnDeath raw, so a failed write could error the build.
- **Fix:** People.build wraps the three humanoid health setup writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass29_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round11.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round11_guard (scripts.test.test_npc_pass29_round11.NpcPass29Round11.test_round11_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round11_guard (scripts.test.test_npc_pass29_round11.NpcPass29Round11.test_round11_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
