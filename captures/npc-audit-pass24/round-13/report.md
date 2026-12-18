# NPC audit pass 24 round 13 - TownFolk.floorAt guards the hit Position Y read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.floorAt read pos.Y raw after the hit Position lookup, so a failed Y read could error floor placement.
- **Fix:** TownFolk.floorAt wraps the hit Position Y read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round13.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
