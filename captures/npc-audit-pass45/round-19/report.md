# NPC audit pass 45 round 19 - DeepWell portal prompt dies without Portal step

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The portal prompt was parented only to the Portal step part; when that part was missing the prompt had no parent and could not be used.
- **Fix:** If prompt is still unparented after the original attach, buildPortal parents it to the portal model as a fallback.
- **Proof method:** `scripts/test/test_npc_pass45_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round19.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round19_fault (scripts.test.test_npc_pass45_round19.NpcPass45Round19.test_round19_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
