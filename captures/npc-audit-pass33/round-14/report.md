# NPC audit pass 33 round 14 - NpcTalk trigger guards linesFor call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk prompt trigger called NpcTalk.linesFor(model.Name, model) raw, so a line lookup error could error the talk press.
- **Fix:** NpcTalk trigger wraps the linesFor call inside pcall and falls back to NpcTalk.DEFAULT lines.
- **Proof method:** `scripts/test/test_npc_pass33_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round14.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round14_guard (scripts.test.test_npc_pass33_round14.NpcPass33Round14.test_round14_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round14_guard (scripts.test.test_npc_pass33_round14.NpcPass33Round14.test_round14_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
