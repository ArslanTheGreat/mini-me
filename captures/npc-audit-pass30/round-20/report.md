# NPC audit pass 30 round 20 - TownFolk start guards CFrame.lookAt call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called CFrame.lookAt(spot, ...) raw, so a failed look CFrame could error the placement loop.
- **Fix:** TownFolk.start wraps the look CFrame call inside pcall and falls back to CFrame.new(spot).
- **Proof method:** `scripts/test/test_npc_pass30_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round20.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round20_guard (scripts.test.test_npc_pass30_round20.NpcPass30Round20.test_round20_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round20_guard (scripts.test.test_npc_pass30_round20.NpcPass30Round20.test_round20_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
