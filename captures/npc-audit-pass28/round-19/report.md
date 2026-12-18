# NPC audit pass 28 round 19 - TalkBox.build guards the divider rule creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build created and styled the WhoRule Frame raw, so a failed rule build could error the talk box build.
- **Fix:** TalkBox.build wraps the WhoRule creation, styling and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass28_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round19.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round19_guard (scripts.test.test_npc_pass28_round19.NpcPass28Round19.test_round19_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round19_guard (scripts.test.test_npc_pass28_round19.NpcPass28Round19.test_round19_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
