# NPC audit pass 42 round 08 - NpcTalk.start guards the total prompt counter increment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start incremented the total prompt counter raw, so a failed counter update could error prompt setup.
- **Fix:** NpcTalk.start wraps the total prompt counter increment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass42_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass42_round08.py` (fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass42/focused-pass42.log`)
- **Regression:** all NPC tests passed (`Ran 852 tests in 9.955s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round08_guard (scripts.test.test_npc_pass42_round08.NpcPass42Round08.test_round08_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
