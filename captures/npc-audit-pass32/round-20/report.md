# NPC audit pass 32 round 20 - People.build guards idText trim inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called trimmed(cfg.id) raw, so a malformed id value could error the build before the id check.
- **Fix:** People.build wraps the id trim inside pcall and falls back to an empty id.
- **Proof method:** `scripts/test/test_npc_pass32_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round20.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round20_guard (scripts.test.test_npc_pass32_round20.NpcPass32Round20.test_round20_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_guard (scripts.test.test_npc_pass32_round20.NpcPass32Round20.test_round20_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
