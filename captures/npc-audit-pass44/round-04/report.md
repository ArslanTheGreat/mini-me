# NPC audit pass 44 round 04 - TalkBox.bindRemote guards the bound connection store inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.bindRemote stored the new bound connection raw, so a failed store could error binding the talk remote.
- **Fix:** TalkBox.bindRemote wraps the bound connection store inside pcall.
- **Proof method:** `scripts/test/test_npc_pass44_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass44_round04.py` (fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`.)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass44/focused-pass44.log`)
- **Regression:** all NPC tests passed (`Ran 892 tests in 10.020s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round04_guard (scripts.test.test_npc_pass44_round04.NpcPass44Round04.test_round04_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
