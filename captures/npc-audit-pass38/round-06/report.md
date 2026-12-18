# NPC audit pass 38 round 06 - NpcTalk trigger guards previous press read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk prompt trigger read last[player] raw, so a bad stored press entry could error the talk press.
- **Fix:** NpcTalk trigger wraps the previous press read inside pcall and falls back to nil.
- **Proof method:** `scripts/test/test_npc_pass38_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass38_round06.py` (fix commit `bb489eb91`; renumbered to pass 38 in `19b85044b` when origin closed pass 37)
- **Before fix:** exit 1 (baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass38/focused-pass38.log`)
- **Regression:** all NPC tests passed (`Ran 772 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round06_guard (scripts.test.test_npc_pass38_round06.NpcPass38Round06.test_round06_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
