# NPC audit pass 46 round 20 - DeepWell girl whose stand fails stays in the spawn folder at the origin on repeat spawns

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** A failed People.stand left the built girl model in DeepWellGirls and the girls table at its default position.
- **Fix:** spawnGirls records standOk, destroys the model and clears DeepWell.girls[girl.id] when the stand returns nil or errors.
- **Proof method:** `scripts/test/test_npc_pass46_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round20.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
