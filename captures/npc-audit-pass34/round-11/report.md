# NPC audit pass 34 round 11 - NpcTalk.nameFor guards titleName call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.nameFor called titleName(label) raw, so a title casing error could error the name fallback.
- **Fix:** NpcTalk.nameFor wraps the titleName call inside pcall and falls back to the plain label.
- **Proof method:** `scripts/test/test_npc_pass34_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round11.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round11_guard (scripts.test.test_npc_pass34_round11.NpcPass34Round11.test_round11_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round11_guard (scripts.test.test_npc_pass34_round11.NpcPass34Round11.test_round11_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
