# NPC audit pass 18 round 10 - TownFolk.nearestDoorway guards the door Name read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.nearestDoorway read d.Name raw and returned it as the doorway name, so a malformed door could carry a non-string name.
- **Fix:** Read d.Name inside pcall and return the door name only when it is a string, else none.
- **Proof method:** `scripts/test/test_npc_pass18_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round10.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
