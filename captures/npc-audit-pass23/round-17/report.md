# NPC audit pass 23 round 17 - People heartbeat guards the player Character read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat read player.Character raw, so a failed Character read could error the whole heartbeat for every person.
- **Fix:** People heartbeat wraps the player Character read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round17.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
