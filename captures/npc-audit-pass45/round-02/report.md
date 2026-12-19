# NPC audit pass 45 round 02 - TalkBox third row sits under the More button

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The third row spans the full -24 width while the More button sits at the right edge, so row 3 lands under More.
- **Fix:** The third row uses UDim2.new(1, -62, 0, 20) to keep clear of the More button; rows 1 and 2 keep -24.
- **Proof method:** `scripts/test/test_npc_pass45_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round02.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round02_fault (scripts.test.test_npc_pass45_round02.NpcPass45Round02.test_round02_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
