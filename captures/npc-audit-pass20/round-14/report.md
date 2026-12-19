# NPC audit pass 20 round 14 - TownFolk guards the old folder destroy on a restart

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start destroyed an existing TownFolk folder raw, so a malformed old folder could error a restart.
- **Fix:** The existing holder destroy is wrapped in pcall.
- **Proof method:** `scripts/test/test_npc_pass20_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round14.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
