# NPC audit pass 42 round 04 - TalkBox.build guards the fallback close button call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build called fallbackClose raw, so a failed close button build could error showing the talk box.
- **Fix:** TalkBox.build wraps the fallback close button call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass42_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass42_round04.py` (fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass42/focused-pass42.log`)
- **Regression:** all NPC tests passed (`Ran 852 tests in 9.955s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round04_guard (scripts.test.test_npc_pass42_round04.NpcPass42Round04.test_round04_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
