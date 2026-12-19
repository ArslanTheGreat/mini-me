# NPC audit pass 45 round 03 - TalkBox shortName adds ellipsis past the name cap

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** shortName clips to MAX_NAME 18 characters and then appends three dots, making a 21-character header.
- **Fix:** shortName re-clips the cut to MAX_NAME - 3 before appending the ellipsis, keeping the header inside the cap.
- **Proof method:** `scripts/test/test_npc_pass45_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round03.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_fault (scripts.test.test_npc_pass45_round03.NpcPass45Round03.test_round03_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
