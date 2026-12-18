# NPC audit pass 25 round 18 - DeepWell.buildPortal guards the old portal lookup and destroy inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildPortal looked up and destroyed the old DeepWellPortal raw, so a failed lookup or destroy could error the portal build.
- **Fix:** DeepWell.buildPortal wraps the old DeepWellPortal lookup and destroy inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round18.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
