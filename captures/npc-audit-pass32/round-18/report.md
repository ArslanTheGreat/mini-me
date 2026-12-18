# NPC audit pass 32 round 18 - NpcTalk clickSpeak guards last[player] write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk clickSpeak wrote last[player] raw, so a failed last-press table write could error the talk path.
- **Fix:** NpcTalk clickSpeak wraps the last[player] write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass32_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round18.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round18_guard (scripts.test.test_npc_pass32_round18.NpcPass32Round18.test_round18_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_guard (scripts.test.test_npc_pass32_round18.NpcPass32Round18.test_round18_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
