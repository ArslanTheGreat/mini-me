# NPC audit pass 44 round 17 - DeepWell.push guards the last dust total store inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.push stored the current last dust total raw, so a failed store could error well progress updates.
- **Fix:** DeepWell.push wraps the last dust total store inside pcall.
- **Proof method:** `scripts/test/test_npc_pass44_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass44_round17.py` (fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`.)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass44/focused-pass44.log`)
- **Regression:** all NPC tests passed (`Ran 892 tests in 10.020s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round17_guard (scripts.test.test_npc_pass44_round17.NpcPass44Round17.test_round17_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
