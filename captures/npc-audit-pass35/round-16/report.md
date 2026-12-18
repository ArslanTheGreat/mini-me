# NPC audit pass 35 round 16 - People.build guards accent and hair colour checks inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called validColour on accent and hair raw, so a bad colour value could error the build.
- **Fix:** People.build wraps the accent and hair colour checks and clears on error.
- **Proof method:** `scripts/test/test_npc_pass35_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass35_round16.py` (fix commit `4737f3189`)
- **Before fix:** exit 1 (`FAIL: test_round16_guard (scripts.test.test_npc_pass35_round16.NpcPass35Round16.test_round16_guard)`; baseline 20 tests had 17 failures and 3 slice errors)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass35/focused-pass35.log`)
- **Regression:** all NPC tests passed (`Ran 712 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round16_guard (scripts.test.test_npc_pass35_round16.NpcPass35Round16.test_round16_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
