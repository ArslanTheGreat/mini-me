# NPC audit pass 45 round 07 - NpcTalk counts and wires a model with no prompt

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** When prompt creation failed, NpcTalk.start kept going with prompt nil, still incremented totalPrompts and dressed for a model with no working prompt.
- **Fix:** NpcTalk.start continues to the next model when prompt is nil, before the totalPrompts increment and wiring.
- **Proof method:** `scripts/test/test_npc_pass45_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round07.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round07_fault (scripts.test.test_npc_pass45_round07.NpcPass45Round07.test_round07_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
