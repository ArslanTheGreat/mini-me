# NPC audit pass 22 round 11 - People heartbeat guards the cleanup model Parent read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat cleanup read entry.model.Parent raw, so a failing Parent read could error the whole heartbeat.
- **Fix:** People heartbeat cleanup wraps entry.model.Parent inside pcall and removes the walker on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round11.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
