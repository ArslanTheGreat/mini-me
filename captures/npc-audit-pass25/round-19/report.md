# NPC audit pass 25 round 19 - DeepWell.start guards the DeepWellControl lookup and old control destroy inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start looked up DeepWellControl and destroyed a wrong-class control raw, so a failed lookup or destroy could error the start before remotes were wired.
- **Fix:** DeepWell.start wraps the DeepWellControl lookup and wrong-class control destroy inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round19.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
