# NPC audit pass 26 round 19 - DeepWell.spawnGirls guards creating, naming and attaching the girls folder inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.spawnGirls created, named and attached the new DeepWellGirls folder raw, so a failed folder build could error the girl spawn.
- **Fix:** DeepWell.spawnGirls wraps creating, naming and attaching the girls folder inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round19.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
