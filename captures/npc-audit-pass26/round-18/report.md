# NPC audit pass 26 round 18 - DeepWell.spawnGirls guards the old DeepWellGirls folder lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.spawnGirls called workspace FindFirstChild for the old DeepWellGirls folder raw, so a failed folder lookup could error the girl spawn.
- **Fix:** DeepWell.spawnGirls wraps the old DeepWellGirls folder lookup inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round18.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
