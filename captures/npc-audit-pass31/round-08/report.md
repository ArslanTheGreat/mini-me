# NPC audit pass 31 round 08 - People.build guards face lookup string.lower call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called string.lower(trimmed(cfg.face)) raw, so a failed face lookup could error the build.
- **Fix:** People.build wraps the face lookup inside pcall and falls back to an empty style.
- **Proof method:** `scripts/test/test_npc_pass31_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round08.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round08_guard (scripts.test.test_npc_pass31_round08.NpcPass31Round08.test_round08_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round08_guard (scripts.test.test_npc_pass31_round08.NpcPass31Round08.test_round08_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
