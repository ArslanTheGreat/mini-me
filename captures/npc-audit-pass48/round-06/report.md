# NPC audit pass 48 round 06 - A missing NPC or finished chain leaves a stale hint or target.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** A missing NPC or finished chain leaves a stale hint or target.
- **Fix:** publish clears Q_NpcTarget, Q_NpcHint, Q_NpcActive, Q_NpcId and Q_NpcDone when the NPC is missing, the step is done or the chain ends.
- **Proof method:** `scripts/test/test_npc_pass48_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix; the map Guidance keeps its map-specific place block. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass48_round06.py` (fix/tests commit `6d6ab1dae`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass48/focused-pass48.log`)
- **Regression:** all NPC tests passed (`Ran 972 tests in 0.768s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round06_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 48 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests in 0.011s OK)
