# NPC audit pass 26 round 11 - People.walkLoop guards the Humanoid lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop called model FindFirstChildOfClass for the Humanoid raw, so a failed Humanoid lookup could error walker setup.
- **Fix:** People.walkLoop wraps the Humanoid lookup inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round11.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
