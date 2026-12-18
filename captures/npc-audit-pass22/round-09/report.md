# NPC audit pass 22 round 09 - People heartbeat guards the player HRP Position read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat read hrp.Position raw after the BasePart check, so a failing player Position read could error the heartbeat.
- **Fix:** People heartbeat wraps the player hrp.Position read inside pcall and uses nil on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round09.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
