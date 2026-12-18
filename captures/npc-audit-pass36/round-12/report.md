# NPC audit pass 36 round 12 - NpcTalk clickSpeak guards previous press read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk clickSpeak read last[player] raw, so a bad stored press entry could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps the previous press read inside pcall and falls back to nil.
- **Proof method:** `scripts/test/test_npc_pass36_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass36_round12.py` (fix commit `80abd4384`)
- **Before fix:** exit 1 (`FAIL: test_round12_guard (scripts.test.test_npc_pass36_round12.NpcPass36Round12.test_round12_guard)`; baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass36/focused-pass36.log`)
- **Regression:** all NPC tests passed (`Ran 732 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round12_guard (scripts.test.test_npc_pass36_round12.NpcPass36Round12.test_round12_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
