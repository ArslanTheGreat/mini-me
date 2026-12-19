# NPC audit pass 39 round 11 - People.rigOf guards the joint FindFirstChild call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.rigOf called model:FindFirstChild raw for each R6 joint, so a failed joint lookup could error the rig scan.
- **Fix:** People.rigOf wraps the joint FindFirstChild call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass39_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass39_round11.py` (fix/tests commit `c2e888415`; origin closed NPC pass 38 while this cycle ran, so this work was renumbered to pass 39 and merged in `f1f46ce25` with origin pass 38 kept intact)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass39/focused-pass39.log`)
- **Regression:** all NPC tests passed (`Ran 792 tests in 9.652s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round11_guard (scripts.test.test_npc_pass39_round11.NpcPass38Round11.test_round11_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
