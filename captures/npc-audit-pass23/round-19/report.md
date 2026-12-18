# NPC audit pass 23 round 19 - TownFolk.start guards attaching a built person to the folder inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start assigned model.Parent raw, so a failed attach could error the town build and leave a half-built person behind.
- **Fix:** TownFolk.start wraps attaching the built person to the holder inside pcall, destroys the model and continues on failure.
- **Proof method:** `scripts/test/test_npc_pass23_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round19.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
