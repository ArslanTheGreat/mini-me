# NPC audit pass 18 round 11 - TownFolk.floorAt reads the hit Position inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.floorAt read hit.Position raw, so a malformed raycast hit errored the floor scan.
- **Fix:** Read hit.Position inside pcall and return nil when the read fails or the value is missing.
- **Proof method:** `scripts/test/test_npc_pass18_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round11.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
