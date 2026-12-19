# NPC audit pass 17 round 07 - TownFolk.start guards the builtFolder.Parent read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start read builtFolder.Parent raw in the second-start guard, so a malformed folder errored start.
- **Fix:** Read builtFolder.Parent inside pcall and reuse the folder only when the read succeeds and it is alive.
- **Proof method:** `scripts/test/test_npc_pass17_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round07.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
