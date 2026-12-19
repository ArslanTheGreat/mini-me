# NPC audit pass 46 round 18 - DeepWell Summon stays dead when the portal model has no Portal step part

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** start looked for the Summon prompt only under Portal step, but buildPortal parents the prompt to the model when that part is missing.
- **Fix:** start falls back to portal Summon direct or recursive lookup before connecting Triggered.
- **Proof method:** `scripts/test/test_npc_pass46_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round18.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
