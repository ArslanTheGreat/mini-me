# NPC audit pass 21 round 12 - People heartbeat reads the live root Position inside pcall and uses that anchor for gaps and recovery

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat read raw root.Position for the anchor, waypoint gap and stuck recovery outside pcall.
- **Fix:** People heartbeat reads root.Position inside pcall and uses that anchor for waypoint gap, direction, pause holds and stuck recovery.
- **Proof method:** `scripts/test/test_npc_pass21_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round12.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
