# NPC audit pass 46 round 04 - TalkBox being moved away mid-dialog leaves the box open

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox had no anchor check, so a teleported or pushed player kept the box open.
- **Fix:** say stores the starting HumanoidRootPart position and watch hides the box after moving more than 12 studs.
- **Proof method:** `scripts/test/test_npc_pass46_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round04.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
