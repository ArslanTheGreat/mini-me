# NPC audit pass 22 round 18 - TownFolk.start guards the holder descendant count scan inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called holder:GetDescendants raw for the Humanoid and part counts, so a failed scan could error the town build report.
- **Fix:** TownFolk.start wraps the holder:GetDescendants count scan inside pcall, uses an empty list on failure and prints #list.
- **Proof method:** `scripts/test/test_npc_pass22_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round18.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
