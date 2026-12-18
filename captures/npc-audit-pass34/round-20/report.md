# NPC audit pass 34 round 20 - TalkBox ready guards ready log print inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox printed its ready log raw at startup, so a print error could stop the script return.
- **Fix:** TalkBox wraps the ready log print inside pcall.
- **Proof method:** `scripts/test/test_npc_pass34_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round20.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round20_guard (scripts.test.test_npc_pass34_round20.NpcPass34Round20.test_round20_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_guard (scripts.test.test_npc_pass34_round20.NpcPass34Round20.test_round20_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
