# NPC audit pass 45 round 20 - DeepWell girls attach to nil without folder

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** When the DeepWellGirls folder failed to build, spawnGirls still built and stored girls with Parent nil so they never appeared.
- **Fix:** spawnGirls returns early when folder is nil, before the spots and girl loop.
- **Proof method:** `scripts/test/test_npc_pass45_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round20.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_fault (scripts.test.test_npc_pass45_round20.NpcPass45Round20.test_round20_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
