# NPC audit pass 46 round 10 - NpcTalk walker collision group leaves the talk click host outside the default query group

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The query host made for mouse talk stayed in HGNPCWalker after People collision group setup.
- **Fix:** attachClick restores host.CollisionGroup to Default after host.CanQuery = true so ray and mouse hits stay in the default group.
- **Proof method:** `scripts/test/test_npc_pass46_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round10.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round10_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
