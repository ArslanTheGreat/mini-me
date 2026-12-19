# NPC audit pass 17 round 06 - TownFolk.start guards the Humanoid count IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called d:IsA on every holder descendant raw in the Humanoid count, so a malformed entry errored start.
- **Fix:** Call d:IsA inside pcall and count only a validated Humanoid.
- **Proof method:** `scripts/test/test_npc_pass17_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round06.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
