# NPC audit pass 34 round 18 - TalkBox.watch guards humanoid call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch called humanoid() raw each tick, so a humanoid lookup error could error the watch loop.
- **Fix:** TalkBox.watch wraps the humanoid call inside pcall and treats failure as no humanoid.
- **Proof method:** `scripts/test/test_npc_pass34_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round18.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round18_guard (scripts.test.test_npc_pass34_round18.NpcPass34Round18.test_round18_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_guard (scripts.test.test_npc_pass34_round18.NpcPass34Round18.test_round18_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
