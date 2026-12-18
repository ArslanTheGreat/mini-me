# NPC audit pass 34 round 09 - NpcTalk trigger guards lastLineFor call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk prompt trigger called lastLineFor(model) raw, so a last line lookup error could error the talk press.
- **Fix:** NpcTalk trigger wraps the lastLineFor call inside pcall and falls back to nil.
- **Proof method:** `scripts/test/test_npc_pass34_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round09.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round09_guard (scripts.test.test_npc_pass34_round09.NpcPass34Round09.test_round09_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round09_guard (scripts.test.test_npc_pass34_round09.NpcPass34Round09.test_round09_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
