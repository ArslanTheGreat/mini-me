# NPC audit pass 30 round 08 - People.eyesOf guards PersonFace attribute read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.eyesOf read model:GetAttribute("PersonFace") raw, so a failed attribute read could error the eye setup.
- **Fix:** People.eyesOf wraps the PersonFace attribute read inside pcall and falls back to the default style.
- **Proof method:** `scripts/test/test_npc_pass30_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round08.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round08_guard (scripts.test.test_npc_pass30_round08.NpcPass30Round08.test_round08_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round08_guard (scripts.test.test_npc_pass30_round08.NpcPass30Round08.test_round08_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
