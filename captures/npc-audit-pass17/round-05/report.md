# NPC audit pass 17 round 05 - TownFolk.cacheDoors rejects a non-string door Name

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.cacheDoors passed d.Name straight to string.lower, so a non-string Name errored the door scan.
- **Fix:** Read d.Name and only lower and match it when it is a string.
- **Proof method:** `scripts/test/test_npc_pass17_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round05.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
