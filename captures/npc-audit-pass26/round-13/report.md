# NPC audit pass 26 round 13 - TownFolk.start guards creating, naming and attaching the TownFolk folder inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start created, named and attached the new TownFolk folder raw, so a failed folder build could error start and leave no folder.
- **Fix:** TownFolk.start wraps creating, naming and attaching the TownFolk folder inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round13.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
