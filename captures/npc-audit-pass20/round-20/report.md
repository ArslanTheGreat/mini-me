# NPC audit pass 20 round 20 - DeepWell spawnGirls guards the old folder destroy

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** spawnGirls destroyed an old DeepWellGirls folder raw, so a malformed old tree could stop the girls spawning.
- **Fix:** The old folder destroy is wrapped in pcall.
- **Proof method:** `scripts/test/test_npc_pass20_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round20.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
