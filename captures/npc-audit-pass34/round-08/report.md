# NPC audit pass 34 round 08 - NpcTalk trigger guards nameFor call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk prompt trigger called nameFor(model) raw, so a name lookup error could error the talk press.
- **Fix:** NpcTalk trigger wraps the nameFor call inside pcall and falls back to the prompt label.
- **Proof method:** `scripts/test/test_npc_pass34_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round08.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round08_guard (scripts.test.test_npc_pass34_round08.NpcPass34Round08.test_round08_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round08_guard (scripts.test.test_npc_pass34_round08.NpcPass34Round08.test_round08_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
