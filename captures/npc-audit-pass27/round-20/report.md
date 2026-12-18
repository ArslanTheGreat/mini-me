# NPC audit pass 27 round 20 - DeepWell.start guards the PlayerAdded and PlayerRemoving connections inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start connected Players.PlayerAdded and PlayerRemoving raw, so a failed listener connect could error start before spawnGirls and the save loop.
- **Fix:** DeepWell.start wraps the PlayerAdded and PlayerRemoving connections inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round20.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
