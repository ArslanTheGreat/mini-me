# NPC audit pass 25 round 20 - DeepWell.start guards the DeepWellRemotes lookup and old remotes destroy inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start looked up DeepWellRemotes and destroyed old remotes raw, so a failed lookup or destroy could error start before remotes were recreated.
- **Fix:** DeepWell.start wraps the DeepWellRemotes lookup and old remotes destroy inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round20.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
