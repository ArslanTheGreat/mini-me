# NPC audit pass 21 round 16 - TownFolk.cacheDoors guards the workspace descendant scan

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.cacheDoors let a workspace descendant scan error stop doorway caching.
- **Fix:** TownFolk.cacheDoors wraps workspace:GetDescendants inside pcall and stops with empty doors on failure.
- **Proof method:** `scripts/test/test_npc_pass21_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round16.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
