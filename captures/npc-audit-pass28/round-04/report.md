# NPC audit pass 28 round 04 - NpcTalk clickSpeak guards nameFor inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk clickSpeak called nameFor(model) raw, so a mouse or tap talk could error before sending the talk box.
- **Fix:** NpcTalk clickSpeak wraps nameFor inside pcall and uses NpcTalk.PROMPT when the name read fails.
- **Proof method:** `scripts/test/test_npc_pass28_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round04.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round04_guard (scripts.test.test_npc_pass28_round04.NpcPass28Round04.test_round04_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_guard (scripts.test.test_npc_pass28_round04.NpcPass28Round04.test_round04_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
