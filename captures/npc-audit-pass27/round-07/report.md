# NPC audit pass 27 round 07 - NpcTalk.start guards the PlayerRemoving connection inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start connected Players.PlayerRemoving raw, so a failed connect could error talk setup before the remote listener and prompt scan.
- **Fix:** NpcTalk.start wraps the PlayerRemoving connection inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round07.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
