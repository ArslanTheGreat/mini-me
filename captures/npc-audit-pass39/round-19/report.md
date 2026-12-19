# NPC audit pass 39 round 19 - DeepWell.pulse guards the ring stone Name check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse read child.Name raw while collecting ring stones, so a failed Name read could error the portal pulse update.
- **Fix:** DeepWell.pulse wraps the ring stone Name check inside pcall.
- **Proof method:** `scripts/test/test_npc_pass39_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass39_round19.py` (fix/tests commit `c2e888415`; origin closed NPC pass 38 while this cycle ran, so this work was renumbered to pass 39 and merged in `f1f46ce25` with origin pass 38 kept intact)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass39/focused-pass39.log`)
- **Regression:** all NPC tests passed (`Ran 792 tests in 9.652s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round19_guard (scripts.test.test_npc_pass39_round19.NpcPass38Round19.test_round19_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
