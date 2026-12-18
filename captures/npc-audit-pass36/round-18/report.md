# NPC audit pass 36 round 18 - TalkBox.watch guards panel open hide call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch called TalkBox.hide() raw when the panel was open, so a hide error could error the watch loop.
- **Fix:** TalkBox.watch wraps the panel open hide call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass36_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass36_round18.py` (fix commit `80abd4384`)
- **Before fix:** exit 1 (`FAIL: test_round18_guard (scripts.test.test_npc_pass36_round18.NpcPass36Round18.test_round18_guard)`; baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass36/focused-pass36.log`)
- **Regression:** all NPC tests passed (`Ran 732 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_guard (scripts.test.test_npc_pass36_round18.NpcPass36Round18.test_round18_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
