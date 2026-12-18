# NPC audit pass 21 round 14 - TownFolk.floorAt guards the workspace raycast

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.floorAt let a workspace raycast error stop town placement.
- **Fix:** TownFolk.floorAt wraps workspace:Raycast inside pcall and returns nil on failure.
- **Proof method:** `scripts/test/test_npc_pass21_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round14.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
