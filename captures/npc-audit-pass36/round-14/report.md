# NPC audit pass 36 round 14 - People.build guards shirt and trousers colour checks inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called validColour on shirt and trousers raw, so a bad colour value could error the build.
- **Fix:** People.build wraps the shirt and trousers colour checks inside pcall and uses the area fallbacks on error.
- **Proof method:** `scripts/test/test_npc_pass36_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass36_round14.py` (fix commit `80abd4384`)
- **Before fix:** exit 1 (`FAIL: test_round14_guard (scripts.test.test_npc_pass36_round14.NpcPass36Round14.test_round14_guard)`; baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass36/focused-pass36.log`)
- **Regression:** all NPC tests passed (`Ran 732 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round14_guard (scripts.test.test_npc_pass36_round14.NpcPass36Round14.test_round14_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
