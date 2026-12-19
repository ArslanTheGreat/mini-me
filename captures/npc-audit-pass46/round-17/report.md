# NPC audit pass 46 round 17 - TownFolk walker loop corners have no floor-sampled points across slopes and stairs

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Loop paths only stored corner waypoints at one floor height, so a slope or stair segment had no intermediate target heights.
- **Fix:** start inserts floorAt-sampled points every 4 studs along each loop segment and passes the dense loopPath to walkLoop.
- **Proof method:** `scripts/test/test_npc_pass46_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round17.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
