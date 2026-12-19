# NPC audit pass 46 round 03 - TalkBox dying mid-dialog leaves the box open

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox watch did not close when the bound humanoid died.
- **Fix:** watch hides the talk box immediately when hum.Health <= 0.
- **Proof method:** `scripts/test/test_npc_pass46_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round03.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
