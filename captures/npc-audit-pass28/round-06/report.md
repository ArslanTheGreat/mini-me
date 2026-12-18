# NPC audit pass 28 round 06 - NpcTalk clickSpeak guards previous speaker lookups inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk clickSpeak read previous.who.Parent and FindFirstChild(HG_LastLine) raw, so a destroyed or hostile previous speaker could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps the previous speaker Parent and child lookup inside pcall and keeps the previous-speaker skip guarded.
- **Proof method:** `scripts/test/test_npc_pass28_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round06.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round06_guard (scripts.test.test_npc_pass28_round06.NpcPass28Round06.test_round06_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round06_guard (scripts.test.test_npc_pass28_round06.NpcPass28Round06.test_round06_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
