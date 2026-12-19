# NPC audit pass 41 round 07 - NpcTalk.start guards the remote wired mark inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start set the remote wired flag raw, so a failed flag write could error talk remote setup.
- **Fix:** NpcTalk.start wraps the remote wired mark inside pcall.
- **Proof method:** `scripts/test/test_npc_pass41_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass41_round07.py` (fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass41/focused-pass41.log`)
- **Regression:** all NPC tests passed (`Ran 832 tests in 9.625s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round07_guard (scripts.test.test_npc_pass41_round07.NpcPass41Round07.test_round07_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
