# NPC audit pass 46 round 16 - TownFolk clearAt treats a stair tread or ramp under the feet as a blocking prop

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** clearAt rejected any collidable overlap in its 4.8 stud box, including the floor or stair tread under the feet.
- **Fix:** clearAt ignores parts whose top is within 0.75 studs of the floor or thin parts within 3 studs, while still rejecting stalls, wells and walls.
- **Proof method:** `scripts/test/test_npc_pass46_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round16.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round16_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
