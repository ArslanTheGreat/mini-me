# NPC audit pass 43 round 03 - TalkBox.bindRemote guards the bound remote record inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.bindRemote stored the bound remote event raw, so a failed store could error binding the talk remote.
- **Fix:** TalkBox.bindRemote wraps the bound remote record inside pcall.
- **Proof method:** `scripts/test/test_npc_pass43_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass43_round03.py` (fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass43/focused-pass43.log`)
- **Regression:** all NPC tests passed (`Ran 872 tests in 10.060s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round03_guard (scripts.test.test_npc_pass43_round03.NpcPass43Round03.test_round03_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
