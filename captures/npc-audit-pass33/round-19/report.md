# NPC audit pass 33 round 19 - TalkBox.build guards row cleanup branch inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build cleared a failed row with rows[index] = nil raw, so a cleanup write error could error the build.
- **Fix:** TalkBox.build wraps the whole row cleanup branch inside pcall and keeps the legacy line.
- **Proof method:** `scripts/test/test_npc_pass33_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round19.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round19_guard (scripts.test.test_npc_pass33_round19.NpcPass33Round19.test_round19_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round19_guard (scripts.test.test_npc_pass33_round19.NpcPass33Round19.test_round19_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
