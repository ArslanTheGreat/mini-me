# NPC audit pass 45 round 08 - NpcTalk shows raw model name for uppercase PersonId

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** nameFor looked up NpcTalk.NAMES only with the raw PersonId, so a legacy uppercase value like SHOPKEEPER skipped the known name.
- **Fix:** nameFor retries the lookup with string.lower(trim(personId)) and returns the known name when found.
- **Proof method:** `scripts/test/test_npc_pass45_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round08.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round08_fault (scripts.test.test_npc_pass45_round08.NpcPass45Round08.test_round08_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
