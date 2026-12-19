# NPC audit pass 27 round 19 - DeepWell.start guards the portal summon prompt lookup and Triggered connection inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start looked up the portal Summon prompt and connected its Triggered handler raw, so a failed portal attach could error start before saving and girl spawn.
- **Fix:** DeepWell.start wraps the portal summon prompt lookup and Triggered connection inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round19.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
