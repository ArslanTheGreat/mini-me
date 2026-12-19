# NPC audit pass 45 round 04 - TalkBox speaker header has no scale limit under Close

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The speaker label had no TextScaled or size constraint, so long uppercase names spilled under the Close button.
- **Fix:** The speaker label sets TextScaled = true and gets a UITextSizeConstraint with MaxTextSize TEXT.
- **Proof method:** `scripts/test/test_npc_pass45_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round04.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_fault (scripts.test.test_npc_pass45_round04.NpcPass45Round04.test_round04_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
