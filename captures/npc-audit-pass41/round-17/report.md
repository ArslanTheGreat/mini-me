# NPC audit pass 41 round 17 - DeepWell.buildPortal guards the ring stone part call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildPortal built each ring stone part raw, so a failed part build could error the portal ring.
- **Fix:** DeepWell.buildPortal wraps the ring stone part call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass41_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass41_round17.py` (fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass41/focused-pass41.log`)
- **Regression:** all NPC tests passed (`Ran 832 tests in 9.625s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round17_guard (scripts.test.test_npc_pass41_round17.NpcPass41Round17.test_round17_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
