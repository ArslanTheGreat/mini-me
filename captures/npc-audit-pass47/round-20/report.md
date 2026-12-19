# NPC audit pass 47 round 20 - A pulled DeepWell girl has no cheer idle pose after Summon.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** A pulled DeepWell girl has no cheer idle pose after Summon.
- **Fix:** animateIdle reads CheerUntil and lifts arms and hops through R6 joint C0, returning to normal idle when it ends.
- **Proof method:** `scripts/test/test_npc_pass47_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass47_round20.py` (fix/tests commit `687bf0041`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass47/focused-pass47.log`)
- **Regression:** all NPC tests passed (`Ran 952 tests in 0.687s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 47 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
