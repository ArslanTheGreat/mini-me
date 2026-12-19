# NPC audit pass 46 round 05 - TalkBox More closes a long conversation instead of paging

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox capped shown at three lines and More always called hide, dropping extra lines.
- **Fix:** say keeps extra unique lines in moreLines; the More handler pages them before the final close, with reset on a new talk.
- **Proof method:** `scripts/test/test_npc_pass46_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round05.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round05_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
