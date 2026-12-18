# NPC audit pass 29 round 06 - TalkBox watch guards panelOpen call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch called panelOpen() raw, so a failed panel check could error the watch loop.
- **Fix:** TalkBox.watch wraps panelOpen() inside pcall and only hides when the guarded result is true.
- **Proof method:** `scripts/test/test_npc_pass29_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round06.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round06_guard (scripts.test.test_npc_pass29_round06.NpcPass29Round06.test_round06_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round06_guard (scripts.test.test_npc_pass29_round06.NpcPass29Round06.test_round06_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
