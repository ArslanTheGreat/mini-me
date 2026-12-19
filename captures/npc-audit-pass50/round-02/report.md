# NPC audit pass 50 round 02 - NpcTalk smith fallback uses no old swing control label.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk smith fallback said Swing fast and you lose the edge while Mine is the live rock prompt.
- **Fix:** NpcTalk smith fallback now says Rush and you lose the edge.
- **Proof method:** `scripts/test/test_npc_pass50_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass50_round02.py` (fix/tests commit `6a54bf462`)
- **Before fix:** exit 1 (20 pass 50 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.016s OK`; see `captures/npc-audit-pass50/focused-pass50.log`)
- **Regression:** all NPC tests passed (`Ran 1012 tests in 0.927s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round02_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 50 Ran 20 tests OK; single round test OK)
