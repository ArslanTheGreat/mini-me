# NPC audit pass 29 round 14 - NpcTalk nameFor guards raw model Name compare inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.nameFor compared DisplayName with model.Name raw, so a failed Name read could error the name lookup.
- **Fix:** NpcTalk.nameFor wraps the model.Name read inside pcall and keeps the shown display name when the read fails.
- **Proof method:** `scripts/test/test_npc_pass29_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round14.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round14_guard (scripts.test.test_npc_pass29_round14.NpcPass29Round14.test_round14_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round14_guard (scripts.test.test_npc_pass29_round14.NpcPass29Round14.test_round14_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
