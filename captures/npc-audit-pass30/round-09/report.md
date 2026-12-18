# NPC audit pass 30 round 09 - TalkBox watch guards bindRemote(live) call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox watch called bindRemote(live) raw when a new remote appeared, so a failed bind could error the watch loop.
- **Fix:** TalkBox watch wraps bindRemote(live) inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round09.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round09_guard (scripts.test.test_npc_pass30_round09.NpcPass30Round09.test_round09_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round09_guard (scripts.test.test_npc_pass30_round09.NpcPass30Round09.test_round09_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
