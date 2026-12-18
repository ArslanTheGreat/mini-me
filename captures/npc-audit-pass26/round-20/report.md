# NPC audit pass 26 round 20 - DeepWell.start guards creating, naming and attaching the new DeepWellControl inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start created, named and attached a new BindableFunction control raw, so a failed control build could error start before the OnInvoke handler.
- **Fix:** DeepWell.start wraps creating, naming and attaching the new DeepWellControl inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round20.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
