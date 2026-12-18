# NPC audit pass 23 round 07 - NpcTalk.start guards the remote FindFirstChild lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called ReplicatedStorage FindFirstChild for HG_Talk raw, so a failed remote lookup could error talk setup.
- **Fix:** NpcTalk.start wraps the existing HG_Talk FindFirstChild lookup inside pcall and creates a fresh remote on failure.
- **Proof method:** `scripts/test/test_npc_pass23_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round07.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
