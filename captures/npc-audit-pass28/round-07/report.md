# NPC audit pass 28 round 07 - NpcTalk clickSpeak guards model Name read before linesFor

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk clickSpeak read model.Name raw when calling linesFor, so a bad Name read could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps model.Name inside pcall and falls back to NpcTalk.PROMPT before linesFor.
- **Proof method:** `scripts/test/test_npc_pass28_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round07.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round07_guard (scripts.test.test_npc_pass28_round07.NpcPass28Round07.test_round07_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round07_guard (scripts.test.test_npc_pass28_round07.NpcPass28Round07.test_round07_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
