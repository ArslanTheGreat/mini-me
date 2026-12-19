# NPC audit pass 43 round 19 - DeepWell.pulse guards the portal beam fallback clear inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse cleared the portal beam handle raw after a failed lookup, so a failed clear could error the portal pulse.
- **Fix:** DeepWell.pulse wraps the portal beam fallback clear inside pcall.
- **Proof method:** `scripts/test/test_npc_pass43_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass43_round19.py` (fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass43/focused-pass43.log`)
- **Regression:** all NPC tests passed (`Ran 872 tests in 10.060s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round19_guard (scripts.test.test_npc_pass43_round19.NpcPass43Round19.test_round19_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
