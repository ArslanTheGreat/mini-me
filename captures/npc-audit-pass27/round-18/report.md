# NPC audit pass 27 round 18 - DeepWell.start guards creating, naming and attaching the remotes folder inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start created, named and attached the DeepWellRemotes folder raw, so a failed folder build could error start before the remotes were created.
- **Fix:** DeepWell.start wraps creating, naming and attaching the remotes folder inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round18.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
