# NPC audit pass 45 round 01 - TalkBox long lines wrap and clip

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox rows set TextWrapped = true at a fixed 20 px height, so a 46-character line wraps and the second row is clipped.
- **Fix:** TalkBox rows now set TextWrapped = false and TextScaled = true inside the existing UITextSizeConstraint.
- **Proof method:** `scripts/test/test_npc_pass45_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round01.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round01_fault (scripts.test.test_npc_pass45_round01.NpcPass45Round01.test_round01_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
