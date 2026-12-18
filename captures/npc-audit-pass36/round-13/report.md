# NPC audit pass 36 round 13 - People.build guards skin colour check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called validColour(skin) raw, so a bad colour value could error the build.
- **Fix:** People.build wraps the skin colour check inside pcall and uses the area fallback on error.
- **Proof method:** `scripts/test/test_npc_pass36_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass36_round13.py` (fix commit `80abd4384`)
- **Before fix:** exit 1 (`FAIL: test_round13_guard (scripts.test.test_npc_pass36_round13.NpcPass36Round13.test_round13_guard)`; baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass36/focused-pass36.log`)
- **Regression:** all NPC tests passed (`Ran 732 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass36_round13.NpcPass36Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
