# NPC audit pass 28 round 20 - TalkBox.build guards the More button creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build created and styled the More TextButton raw, so a failed More build could error the talk box build.
- **Fix:** TalkBox.build wraps the More button creation, styling and attachment inside pcall and clears more on failure.
- **Proof method:** `scripts/test/test_npc_pass28_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round20.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round20_guard (scripts.test.test_npc_pass28_round20.NpcPass28Round20.test_round20_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_guard (scripts.test.test_npc_pass28_round20.NpcPass28Round20.test_round20_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
